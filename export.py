"""Run each file in queries/ and save the result as a CSV for Excel or Power BI.

Usage: python export.py [database file]
"""
import csv
import sqlite3
import sys
from pathlib import Path

BASE = Path(__file__).parent


def export(database, out_dir):
    if not Path(database).exists():
        sys.exit(f"No database at {database}. Play a game first.")
    out_dir.mkdir(exist_ok=True)
    db = sqlite3.connect(database)
    for query in sorted((BASE / "queries").glob("*.sql")):
        rows = db.execute(query.read_text())
        target = out_dir / f"{query.stem}.csv"
        with target.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(column[0] for column in rows.description)
            writer.writerows(rows)
        print(f"Saved {target}")
    db.close()


if __name__ == "__main__":
    export(sys.argv[1] if len(sys.argv) > 1 else BASE / "instance" / "simulator.db", BASE / "exports")
