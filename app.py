"""Phishing Inbox Simulator: a fake inbox that records which scams fool people."""
import os
import random
import secrets
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from flask import Flask, abort, g, redirect, render_template, request, session, url_for

from emails import BOSS, EMAILS, EMAILS_BY_ID, KNOWN_SENDERS

BASE = Path(__file__).parent


def load_secret_key():
    """The key that signs cookies. The server sets it; on a laptop we save one to a file."""
    if os.environ.get("SECRET_KEY"):
        return os.environ["SECRET_KEY"]
    key_file = BASE / "instance" / "secret_key"
    if not key_file.exists():
        key_file.parent.mkdir(exist_ok=True)
        key_file.write_text(secrets.token_hex(32))
        key_file.chmod(0o600)
    return key_file.read_text()


def init_db(path):
    """Create the tables if needed and copy the emails into the database."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path)
    db.executescript((BASE / "schema.sql").read_text())
    db.executemany(
        """INSERT INTO emails (id, subject, is_scam, trick)
           VALUES (:id, :subject, :is_scam, :trick)
           ON CONFLICT (id) DO UPDATE SET
               subject = excluded.subject, is_scam = excluded.is_scam, trick = excluded.trick""",
        EMAILS,
    )
    db.commit()
    db.close()


def is_correct(email, choice):
    return choice == ("report" if email["is_scam"] else "safe")


def create_app(database=None):
    app = Flask(__name__)
    app.config.update(
        SECRET_KEY=load_secret_key(),
        DATABASE=str(database or os.environ.get("DATABASE") or BASE / "instance" / "simulator.db"),
        SESSION_COOKIE_SAMESITE="Lax",  # other sites can't submit answers for a player
        SESSION_COOKIE_SECURE=os.environ.get("HTTPS_ONLY") == "1",
    )
    init_db(app.config["DATABASE"])

    def get_db():
        """One database connection per page request."""
        if "db" not in g:
            g.db = sqlite3.connect(app.config["DATABASE"])
            g.db.execute("PRAGMA foreign_keys = ON")
        return g.db

    @app.teardown_appcontext
    def close_db(_error):
        db = g.pop("db", None)
        if db is not None:
            db.close()

    def get_choices(player_id):
        """This player's answers so far, as {email_id: choice}."""
        return dict(get_db().execute(
            "SELECT email_id, choice FROM answers WHERE player_id = ?", (player_id,)))

    @app.get("/")
    def start():
        return render_template("start.html", senders=KNOWN_SENDERS, boss=BOSS,
                               playing="player_id" in session)

    @app.post("/start")
    def begin():
        session.clear()
        session["player_id"] = secrets.token_hex(8)
        return redirect(url_for("inbox"))

    @app.get("/inbox")
    def inbox():
        player_id = session.get("player_id")
        if not player_id:
            return redirect(url_for("start"))
        # Each player gets their own order, which stays the same when they reload.
        # This stops one email always benefiting from what earlier ones taught.
        order = random.Random(player_id).sample(EMAILS, len(EMAILS))
        return render_template("inbox.html", emails=order, choices=get_choices(player_id),
                               is_correct=is_correct)

    @app.get("/email/<int:email_id>")
    def show_email(email_id):
        player_id = session.get("player_id")
        if not player_id:
            return redirect(url_for("start"))
        email = EMAILS_BY_ID.get(email_id) or abort(404)
        choices = get_choices(player_id)
        choice = choices.get(email_id)
        return render_template("email.html", email=email, choice=choice,
                               correct=is_correct(email, choice),
                               finished=len(choices) == len(EMAILS),
                               senders=KNOWN_SENDERS, boss=BOSS)

    @app.post("/email/<int:email_id>")
    def answer(email_id):
        player_id = session.get("player_id")
        if not player_id:
            return redirect(url_for("start"))
        if email_id not in EMAILS_BY_ID:
            abort(404)
        choice = request.form.get("choice")
        if choice not in ("safe", "report"):
            abort(400)
        db = get_db()
        # OR IGNORE keeps the first answer, so nobody can change it after seeing the clues.
        db.execute(
            "INSERT OR IGNORE INTO answers (player_id, email_id, choice, time) VALUES (?, ?, ?, ?)",
            (player_id, email_id, choice, datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")),
        )
        db.commit()
        return redirect(url_for("show_email", email_id=email_id))

    @app.get("/results")
    def results():
        player_id = session.get("player_id")
        if not player_id:
            return redirect(url_for("start"))
        choices = get_choices(player_id)
        if len(choices) < len(EMAILS):
            return redirect(url_for("inbox"))
        wrong = [e for e in EMAILS if not is_correct(e, choices[e["id"]])]
        return render_template("results.html", total=len(EMAILS), score=len(EMAILS) - len(wrong),
                               fooled=[e for e in wrong if e["is_scam"]],
                               false_alarms=[e for e in wrong if not e["is_scam"]])

    return app


if __name__ == "__main__":
    create_app().run(debug=True)
