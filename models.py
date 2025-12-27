from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Girl(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    image = db.Column(db.String(100), nullable=True)
    wins = db.Column(db.Integer, default=0)
    games = db.Column(db.Integer, default=0)


class Match(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    girl_a = db.Column(db.Integer, nullable=False)
    girl_b = db.Column(db.Integer, nullable=False)
    winner = db.Column(db.Integer, nullable=False)
