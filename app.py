
# ================== IMPORTS ==================
import os
import pandas as pd
import pytz

from datetime import datetime
from functools import wraps
from urllib.parse import unquote

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    make_response,
    abort
)

from flask_sqlalchemy import SQLAlchemy
from flask_login import (
    LoginManager,
    login_user,
    logout_user,
    login_required,
    current_user
)

from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy import func

from models import User, WatchHistory, AdminActivity, db
from chatbot.routes import chatbot_bp


# ================== ADMIN HELPERS ==================
ADMIN_USERNAME = "Admin"
ADMIN_PASSWORD = "admin123"

def is_admin():
    return current_user.is_authenticated and current_user.username == "Admin"

def admin_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != "admin":
            abort(403)
        return view(*args, **kwargs)
    return wrapped_view


# ================== APP SETUP ==================
import os
from dotenv import load_dotenv

load_dotenv()

# print("SECRET:", os.getenv("SECRET_KEY"))
# print("API:", os.getenv("API_KEY"))

from flask import Flask
app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")


app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///movieflix.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
app.register_blueprint(chatbot_bp)

with app.app_context():
    db.create_all()


# ================== TIMEZONE ==================
IST = pytz.timezone("Asia/Kolkata")

def utc_to_ist(utc_time):
    if utc_time is None:
        return None
    return utc_time.replace(tzinfo=pytz.utc).astimezone(IST)

@app.context_processor
def inject_utc_to_ist():
    return dict(utc_to_ist=utc_to_ist)


# ================== NO CACHE ==================
def no_cache(view):
    @wraps(view)
    def no_cache_view(*args, **kwargs):
        response = make_response(view(*args, **kwargs))
        response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
        response.headers["Pragma"] = "no-cache"
        response.headers["Expires"] = "0"
        return response
    return no_cache_view


# ================== LOGIN MANAGER ==================
login_manager = LoginManager()
login_manager.login_view = "login"
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


# ================== ROOT ==================
@app.route("/")
def root():
    return redirect(url_for("login"))


# ================== LOGIN ==================
@app.route("/login", methods=["GET", "POST"])
@no_cache
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        # ADMIN LOGIN
        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            admin = User.query.filter_by(username="Admin").first()
            if not admin:
                admin = User(
                    username="Admin",
                    password_hash=generate_password_hash(password),
                    role="admin"
                )
                db.session.add(admin)
                db.session.commit()

            login_user(admin)

            db.session.add(AdminActivity(
                action="Admin Logged In",
                description="Successful login from dashboard"
            ))
            db.session.commit()

            return redirect(url_for("admin_dashboard"))

        # USER LOGIN
        user = User.query.filter_by(username=username).first()
        if not user or not check_password_hash(user.password_hash, password):
            return render_template("auth/login.html", error="Invalid credentials")

        login_user(user)
        user.last_login = datetime.utcnow()
        db.session.commit()
        return redirect(url_for("home"))

    return render_template("auth/login.html")


# ================== SIGNUP ==================
@app.route("/signup", methods=["GET", "POST"])
@no_cache
def signup():
    if current_user.is_authenticated:
        return redirect(url_for("home"))

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        confirm = request.form["confirm_password"]

        if password != confirm:
            return render_template("auth/signup.html", error="Passwords do not match")

        if User.query.filter_by(username=username).first():
            return render_template("auth/signup.html", error="Username already exists")

        user = User(
            username=username,
            password_hash=generate_password_hash(password),
            role="user"
        )

        db.session.add(user)
        db.session.commit()
        login_user(user)
        return redirect(url_for("home"))

    return render_template("auth/signup.html")


# ================== FORGOT / RESET PASSWORD ==================
@app.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():
    if request.method == "POST":
        username = request.form["username"]
        user = User.query.filter_by(username=username).first()
        if not user:
            return render_template("auth/forgot_password.html", error="User not found")
        return redirect(url_for("reset_password", user_id=user.id))
    return render_template("auth/forgot_password.html")

@app.route("/reset-password/<int:user_id>", methods=["GET", "POST"])
def reset_password(user_id):
    user = User.query.get(user_id)
    if not user:
        return redirect(url_for("login"))

    if request.method == "POST":
        password = request.form["password"]
        confirm = request.form["confirm_password"]
        if password != confirm:
            return render_template("auth/reset_password.html", error="Passwords do not match", user_id=user_id)
        user.password_hash = generate_password_hash(password)
        db.session.commit()
        return redirect(url_for("login"))

    return render_template("auth/reset_password.html", user_id=user_id)


# ================== HOME ==================
@app.route("/home")
@login_required
@no_cache
def home():
    movies_df = pd.read_csv("data/movies.csv")
    movies_df.columns = movies_df.columns.str.lower()

    return render_template(
        "user/index.html",
        trending=movies_df.head(10).to_dict("records"),
        top_rated=movies_df.sort_values(by="rating", ascending=False).head(6).to_dict("records"),
        comedy_movies=movies_df[movies_df["genre"] == "Comedy"].to_dict("records"),
        thriller_movies=movies_df[movies_df["genre"] == "Thriller"].to_dict("records"),
        suspense_movies=movies_df[movies_df["genre"] == "Suspense"].to_dict("records"),
        horror_movies=movies_df[movies_df["genre"] == "Horror"].to_dict("records"),
        history=WatchHistory.query.filter_by(user_id=current_user.id).all()
    )


# ================== SEARCH ==================
@app.route("/search")
@login_required
def search():
    query = request.args.get("q", "").lower()
    movies = pd.read_csv("data/movies.csv")
    results = movies[movies["title"].str.lower().str.contains(query)].to_dict("records")
    return render_template("user/search_results.html", results=results, query=query)


# ================== USER DASHBOARD ==================
@app.route("/dashboard")
@login_required
@no_cache
def dashboard():
    movies_df = pd.read_csv("data/movies.csv")
    top_rated = movies_df.sort_values(by="rating", ascending=False).head(6).to_dict("records")
    history = WatchHistory.query.filter_by(user_id=current_user.id).all()
    return render_template("user/dashboard.html", history=history, top_rated=top_rated)


# ================== WATCH MOVIE ==================
@app.route("/watch/<movie_title>")
@login_required
def watch_movie(movie_title):
    db.session.add(WatchHistory(
        movie_title=movie_title,
        user_id=current_user.id,
        watched_at=datetime.utcnow()
    ))
    db.session.commit()
    return redirect(url_for("dashboard"))


# ================== MOVIE DETAILS ==================
@app.route("/movie/<title>")
@login_required
def movie_details(title):
    title = unquote(title)
    movies_df = pd.read_csv("data/movies.csv")
    movie = movies_df[movies_df["title"].str.lower() == title.lower()].to_dict("records")
    if not movie:
        return redirect(url_for("home"))
    return render_template("user/movie_details.html", movie=movie[0])


# =====================================================
# ================== ADMIN ROUTES ======================
# =====================================================

@app.route("/admin/dashboard")
@login_required
@no_cache
def admin_dashboard():
    if not is_admin():
        return redirect(url_for("home"))

    users = User.query.all()
    history = WatchHistory.query.order_by(WatchHistory.id.desc()).limit(5).all()
    movies = pd.read_csv("data/movies.csv")

    return render_template(
        "admin/dashboard.html",
        user_count=len(users),
        movie_count=len(movies),
        view_count=len(history),
        recent_users=users[-5:],
        recent_history=history
    )

# ================== ADMIN PROFILE ==================
@app.route("/admin/profile")
@login_required
@admin_required
def admin_profile():
    return render_template("admin/profile.html")
# ================== ADMIN CHANGE PASSWORD ==================
@app.route("/admin/change-password", methods=["GET", "POST"])
@login_required
@admin_required
def admin_change_password():
    return render_template("admin/change_password.html")



@app.route("/admin/login-users")
@login_required
@admin_required
def admin_login_users():
    users = User.query.filter(User.last_login.isnot(None)).order_by(User.last_login.desc()).all()
    return render_template("admin/login_users.html", users=users)

@app.route("/admin/movies")
@login_required
@admin_required
def admin_movies():
    movies = pd.read_csv("data/movies.csv").to_dict("records")
    return render_template("admin/movies.html", movies=movies)

@app.route("/admin/add-movie", methods=["GET", "POST"])
@login_required
@admin_required
def admin_add_movie():
    if request.method == "POST":
        df = pd.read_csv("data/movies.csv")
        title = request.form["title"].strip()
        if title.lower() in df["title"].str.lower().values:
            return render_template("admin/add_movie.html", error="Movie already exists!")
        new_id = df["id"].max() + 1 if not df.empty else 1
        df = pd.concat([df, pd.DataFrame([{
            "id": new_id,
            "title": title,
            "overview": request.form["overview"],
            "genre": request.form["genre"],
            "image": request.form["image"],
            "rating": float(request.form["rating"]),
            "release_date": request.form["release_date"],
            "trailer_id": request.form["trailer_id"]
        }])])
        df.to_csv("data/movies.csv", index=False)

        db.session.add(AdminActivity(action="Movie Added", description=f"Added movie: {title}"))
        db.session.commit()

        return redirect(url_for("admin_movies"))

    return render_template("admin/add_movie.html")


@app.route("/admin/delete-movie/<int:movie_id>", methods=["POST"])
@login_required
def admin_delete_movie(movie_id):
    if current_user.username != ADMIN_USERNAME:
        return redirect(url_for("home"))

    df = pd.read_csv("data/movies.csv")
    df = df[df["id"] != movie_id]
    df.to_csv("data/movies.csv", index=False)

    return redirect(url_for("admin_movies"))


@app.route("/admin/views")
@login_required
@admin_required
def admin_views():
    history = WatchHistory.query.order_by(WatchHistory.id.desc()).all()
    return render_template("admin/views.html", history=history)

@app.route("/admin/watch-history")
@login_required
@admin_required
def admin_watch_history():
    history = (
        db.session.query(WatchHistory, User)
        .select_from(WatchHistory)  # 🔥 VERY IMPORTANT
        .join(User, User.id == WatchHistory.user_id)
        .order_by(WatchHistory.watched_at.desc())
        .all()
    )

    user_history = {}

    for entry, user in history:
        if user.id not in user_history:
            user_history[user.id] = {
                "username": user.username,
                "records": []
            }

        user_history[user.id]["records"].append({
            "movie": entry.movie_title,
            "time": entry.watched_at
        })

    return render_template(
        "admin/watch_history.html",
        user_history=user_history
    )

@app.route("/most_watched_movies")
@login_required
@admin_required
def most_watched_movies():
    data = db.session.query(
        WatchHistory.movie_title,
        func.count(WatchHistory.movie_title)
    ).group_by(WatchHistory.movie_title).all()

    labels = [d[0] for d in data]
    values = [d[1] for d in data]

    return render_template("admin/most_watched_chart.html", labels=labels, values=values)

@app.route("/admin/about")
@login_required
@admin_required
def admin_about():
    return render_template("admin/about.html")


# ================== LOGOUT ==================
@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("login"))


# ================== RUN ==================
if __name__ == "__main__":
    app.run(debug=True)
