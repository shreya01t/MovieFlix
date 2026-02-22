from app import app, db
from models import Movie

with app.app_context():

    movies = [

        # ---------------- COMEDY ----------------
        Movie(title="3 Idiots", image="3_idiots.jpg", genre="Comedy", rating=9.1),
        Movie(title="Munna Bhai MBBS", image="munna_bhai.jpg", genre="Comedy", rating=8.9),
        Movie(title="Hera Pheri", image="hera_pheri.jpg", genre="Comedy", rating=8.8),
        Movie(title="Dilwale Dulhania Le Jayenge", image="ddlj.jpg", genre="Comedy", rating=9.5),

        # ---------------- THRILLER ----------------
        Movie(title="KGF 2", image="kgf2.jpg", genre="Thriller", rating=9.2),
        Movie(title="Drishyam", image="drishyam.jpg", genre="Thriller", rating=9.0),
        Movie(title="Andhadhun", image="andhadhun.jpg", genre="Thriller", rating=8.9),
        Movie(title="Inception", image="inception.jpg", genre="Thriller", rating=9.0),

        # ---------------- SUSPENSE ----------------
        Movie(title="A Wednesday", image="a_wednesday.jpg", genre="Suspense", rating=8.9),
        Movie(title="Talvar", image="talvar.jpg", genre="Suspense", rating=8.7),
        Movie(title="Kahaani", image="kahaani.jpg", genre="Suspense", rating=8.6),
        Movie(title="Ratsasan", image="ratsasan.jpg", genre="Suspense", rating=8.8),

        # ---------------- HORROR ----------------
        Movie(title="Tumbbad", image="tumbbad.jpg", genre="Horror", rating=8.5),
        Movie(title="Stree", image="stree.jpg", genre="Horror", rating=8.2),
        Movie(title="Bhool Bhulaiyaa", image="bhool_bhulaiyaa.jpg", genre="Horror", rating=8.0),
        Movie(title="Bhoot", image="bhoot.jpg", genre="Horror", rating=7.8),
    ]

    db.session.add_all(movies)
    db.session.commit()

    print("✅ Movies inserted successfully!")
