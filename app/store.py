from contextlib import contextmanager
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    username TEXT UNIQUE NOT NULL,
    role TEXT NOT NULL CHECK (role IN ('solicitante', 'tecnico')),
    password_hash TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS sessions (
    digest TEXT PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users,
    csrf TEXT NOT NULL,
    expires INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS tickets (
    id INTEGER PRIMARY KEY,
    requester_id INTEGER NOT NULL REFERENCES users,
    technician_id INTEGER NOT NULL REFERENCES users,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'Abierto'
        CHECK (status IN ('Abierto', 'En curso', 'Resuelto'))
);
CREATE TABLE IF NOT EXISTS attempts (
    bucket TEXT PRIMARY KEY,
    count INTEGER NOT NULL,
    expires INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS sessions_expiry ON sessions(expires);
CREATE INDEX IF NOT EXISTS attempts_expiry ON attempts(expires);
"""


@contextmanager
def connect(path):
    db = sqlite3.connect(path, timeout=5)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    try:
        with db:
            yield db
    finally:
        db.close()


def initialize(path, accounts):
    with connect(path) as db:
        db.executescript(SCHEMA)
        db.execute("DELETE FROM sessions")
        db.executemany(
            """INSERT INTO users(username, role, password_hash) VALUES (?, ?, ?)
               ON CONFLICT(username) DO UPDATE SET password_hash = excluded.password_hash""",
            accounts,
        )


def reserve_attempt(db, buckets, now, window):
    db.execute("BEGIN IMMEDIATE")
    db.execute("DELETE FROM attempts WHERE expires <= ?", (now,))
    for bucket, limit in buckets:
        row = db.execute("SELECT count FROM attempts WHERE bucket = ?", (bucket,)).fetchone()
        if row and row["count"] >= limit:
            return False
    db.executemany(
        """INSERT INTO attempts(bucket, count, expires) VALUES (?, 1, ?)
           ON CONFLICT(bucket) DO UPDATE SET count = count + 1""",
        [(bucket, now + window) for bucket, _ in buckets],
    )
    return True
