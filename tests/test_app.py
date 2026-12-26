import csv
import sqlite3
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent))
from app import create_app
from emails import EMAILS
from export import export


@pytest.fixture
def db_path(tmp_path):
    return tmp_path / "test.db"


@pytest.fixture
def app(db_path):
    return create_app(db_path)


def play(app, choose):
    """Play a whole game, using choose(email) for each answer."""
    client = app.test_client()
    client.post("/start")
    for email in EMAILS:
        client.post(f"/email/{email['id']}", data={"choice": choose(email)})
    return client


def right(email):
    return "report" if email["is_scam"] else "safe"


def rows(db_path, sql):
    db = sqlite3.connect(db_path)
    result = db.execute(sql).fetchall()
    db.close()
    return result


def test_six_real_and_six_scams_with_different_tricks():
    scams = [e for e in EMAILS if e["is_scam"]]
    assert len(EMAILS) == 12 and len(scams) == 6
    assert len({e["trick"] for e in scams}) == 6


def test_every_answer_is_saved(app, db_path):
    client = play(app, right)
    assert rows(db_path, "SELECT COUNT(*) FROM answers") == [(12,)]
    assert b"12 out of 12" in client.get("/results").data


def test_first_answer_is_kept(app, db_path):
    client = app.test_client()
    client.post("/start")
    client.post("/email/2", data={"choice": "safe"})
    client.post("/email/2", data={"choice": "report"})
    assert rows(db_path, "SELECT choice FROM answers") == [("safe",)]


def test_clues_are_hidden_until_answered(app):
    client = app.test_client()
    client.post("/start")
    assert b"The trick was" not in client.get("/email/2").data
    page = client.post("/email/2", data={"choice": "safe"}, follow_redirects=True).data
    assert b"Not quite" in page and b"fake delivery" in page


def test_bad_requests(app, db_path):
    client = app.test_client()
    assert client.post("/email/1", data={"choice": "safe"}).status_code == 302  # not started
    client.post("/start")
    assert client.post("/email/1", data={"choice": "maybe"}).status_code == 400
    assert client.post("/email/99", data={"choice": "safe"}).status_code == 404
    assert client.get("/email/99").status_code == 404
    assert client.get("/results").status_code == 302  # not finished
    assert rows(db_path, "SELECT COUNT(*) FROM answers") == [(0,)]


def test_restarting_keeps_answers(app, db_path):
    play(app, right)
    create_app(db_path)
    assert rows(db_path, "SELECT COUNT(*) FROM answers") == [(12,)]


def test_export(app, db_path, tmp_path):
    play(app, right)
    play(app, lambda e: "safe")
    unfinished = app.test_client()
    unfinished.post("/start")
    unfinished.post("/email/1", data={"choice": "report"})
    export(db_path, tmp_path / "out")

    def read(name):
        with open(tmp_path / "out" / name, newline="") as f:
            return list(csv.DictReader(f))

    assert [r["percent_fooled"] for r in read("1_tricks.csv")] == ["50.0"] * 6
    assert [r["score"] for r in read("2_scores.csv")] == ["12", "6"]
    assert read("3_false_alarms.csv")[0]["percent_reported"] == "33.3"
