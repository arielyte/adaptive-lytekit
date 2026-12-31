"""Shared append-only event journal and v1 continuation format."""
import json
import sqlite3


def connect(path):
    db = sqlite3.connect(path)
    db.execute("""CREATE TABLE IF NOT EXISTS events (
        id INTEGER PRIMARY KEY, account TEXT, occurred TEXT, detail TEXT
    )""")
    return db


def append(db, account, occurred, detail):
    with db:
        return db.execute("INSERT INTO events(account, occurred, detail) VALUES (?, ?, ?)",
                          (account, occurred, detail)).lastrowid


def encode(account, day, zone, last_id, ceiling):
    return json.dumps([account, day, zone, last_id, ceiling], separators=(",", ":"))


def decode(token, account, day, zone):
    values = json.loads(token)
    if (not isinstance(values, list) or len(values) != 5 or values[:3] != [account, day, zone]
            or any(type(v) is not int for v in values[3:]) or not 0 < values[3] <= values[4]):
        raise ValueError("invalid cursor")
    return values[3], values[4]
