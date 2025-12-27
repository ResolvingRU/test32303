from flask import Flask, render_template, redirect, url_for, session
from models import db, Girl, Match
from data import init_girls
import random

MAX_ROUNDS = 15

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"
app.config["SECRET_KEY"] = "secret-key"

db.init_app(app)

with app.app_context():
    db.create_all()
    init_girls()


def get_pair():
    girls = Girl.query.all()
    used = session.get("used_pairs", [])

    attempts = 0
    while attempts < 50:
        a, b = random.sample(girls, 2)
        pair = sorted([a.id, b.id])
        if pair not in used:
            used.append(pair)
            session["used_pairs"] = used
            return a, b
        attempts += 1

    return random.sample(girls, 2)


@app.route("/")
def vote():
    if "round" not in session:
        session["round"] = 0
        session["used_pairs"] = []

    if session["round"] >= MAX_ROUNDS:
        return redirect(url_for("results"))

    a, b = get_pair()
    return render_template("vote.html", a=a, b=b, round=session["round"] + 1, max_rounds=MAX_ROUNDS)


@app.route("/choose/<int:winner>/<int:loser>")
def choose(winner, loser):
    win = Girl.query.get(winner)
    lose = Girl.query.get(loser)

    win.wins += 1
    win.games += 1
    lose.games += 1

    db.session.add(Match(girl_a=winner, girl_b=loser, winner=winner))
    db.session.commit()

    session["round"] += 1
    return redirect(url_for("vote"))


@app.route("/results")
def results():
    girls = Girl.query.order_by(Girl.wins.desc()).all()
    return render_template("results.html", girls=girls)


@app.route("/reset")
def reset():
    session.clear()
    return redirect(url_for("vote"))


if __name__ == "__main__":
    app.run(debug=True)
