# Phishing Inbox Simulator

A fake inbox where people decide whether each email is safe or a scam. Their answers show
which tricks fool people most.

Phishing is one of the most common ways companies get hacked, and training works better when
you know what people actually fall for.

![An email in the simulator with its clues](docs/email.png)

## How it works

1. A player gets a random number. No name or email is asked for.
2. They read 12 emails, 6 real and 6 scams, in an order shuffled for each player.
3. They pick **Safe** or **Report**, then see whether they were right and what the clues were.
4. Every answer is saved in SQLite, and SQL queries turn the answers into chart data.

Each scam uses one main trick: urgency, fake boss, fake delivery, prize, password reset or fake invoice.
All companies are made up, and the links in the emails can't be clicked.

| File | What it does |
|---|---|
| `app.py` | The website |
| `emails.py` | The 12 emails and their clues |
| `schema.sql` | The two database tables |
| `queries/` | One SQL query per chart |
| `export.py` | Saves the query results as CSV files |
| `tests/` | Automatic checks |
| `deploy/` | Server setup, HTTPS and backups |

## Run it

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/python app.py
```

Open http://127.0.0.1:5000. On Windows, use `.venv\Scripts\` in place of `.venv/bin/`.

Run the tests with `.venv/bin/python -m pytest`. To put it online, follow [deploy/README.md](deploy/README.md).

## Make the charts

`.venv/bin/python export.py` creates three files in `exports/` to open in Excel or Power BI:
most effective tricks, player scores, and real emails wrongly reported.
To use the server's data, download a backup and add its path to the command.

## What I found

_To be added once 20 to 30 people have played._

## Limits

- There is one email per trick, so results show which *email* fooled people, not proof that the trick itself is stronger.
- Players know it is a test, so they are more careful than they would be at work.
- Players learn from the clues as they go. Shuffling the order spreads that effect out.
