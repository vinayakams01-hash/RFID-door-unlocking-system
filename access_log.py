"""Audit trail: every card scan is saved in a SQLite table."""
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS access_log (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    ts      TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    card_id TEXT NOT NULL,
    event   TEXT NOT NULL
)
"""


class AccessLog:
    def __init__(self, path="access_log.db"):
        self.con = sqlite3.connect(path)
        self.con.execute(SCHEMA)
        self.con.commit()

    def record(self, card_id, event):
        self.con.execute("INSERT INTO access_log (card_id, event) VALUES (?, ?)",
                         (str(card_id), str(event)))
        self.con.commit()

    def recent(self, n=10):
        return self.con.execute(
            "SELECT ts, card_id, event FROM access_log ORDER BY id DESC LIMIT ?", (n,)
        ).fetchall()

    def counts(self):
        return dict(self.con.execute(
            "SELECT event, COUNT(*) FROM access_log GROUP BY event ORDER BY COUNT(*) DESC"
        ).fetchall())

    def close(self):
        self.con.close()
