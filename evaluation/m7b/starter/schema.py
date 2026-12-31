import sqlite3


def connect(path):
    db = sqlite3.connect(path)
    db.executescript("""
        CREATE TABLE IF NOT EXISTS bins (
            sku TEXT NOT NULL, location TEXT NOT NULL, revision INTEGER NOT NULL,
            quantity INTEGER NOT NULL, PRIMARY KEY (sku, location)
        );
        CREATE TABLE IF NOT EXISTS totals (
            sku TEXT PRIMARY KEY, quantity INTEGER NOT NULL CHECK (quantity >= 0)
        );
    """)
    return db
