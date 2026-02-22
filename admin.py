from flask import Blueprint, render_template, request, redirect

admin = Blueprint("admin", __name__, url_prefix="/admin")

@admin.route("/login")
def admin_login():
    return render_template("admin/admin_login.html")

@admin.route("/dashboard")
def admin_dashboard():
    return render_template("admin/admin_dashboard.html")

@admin.route("/movies")
def manage_movies():
    return render_template("admin/manage_movies.html")
