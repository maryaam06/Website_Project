CREATE TABLE IF NOT EXISTS emails (
    id      INTEGER PRIMARY KEY,
    subject TEXT    NOT NULL,
    is_scam INTEGER NOT NULL CHECK (is_scam IN (0, 1)),
    trick   TEXT                      -- NULL for real emails
);

CREATE TABLE IF NOT EXISTS answers (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    player_id TEXT    NOT NULL,       -- random, never a name or email
    email_id  INTEGER NOT NULL REFERENCES emails (id),
    choice    TEXT    NOT NULL CHECK (choice IN ('safe', 'report')),
    time      TEXT    NOT NULL,       -- UTC
    UNIQUE (player_id, email_id)      -- one answer per email per player
);
