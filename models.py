from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()   # ✅ ONLY DB INSTANCE

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True)
    password_hash = db.Column(db.String(200))
    role = db.Column(db.String(20), default="user")
    
    last_login = db.Column(db.DateTime)

class WatchHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    movie_title = db.Column(db.String(200))
    user_id = db.Column(db.Integer)
    watched_at = db.Column(db.DateTime, default=datetime.utcnow)

class AdminActivity(db.Model):
    __tablename__ = "admin_activity"

    id = db.Column(db.Integer, primary_key=True)
    action = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Movie(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    image = db.Column(db.String(200), nullable=False)
    genre = db.Column(db.String(50), nullable=False)
    rating = db.Column(db.Float)