"""One immutable CSV per database. Rows can repeat legitimately."""
import csv
import os
import sqlite3
import sys


def interrupt(point, index):
    if sys.argv[3] == f"{point}:{index}":
        os._exit(73)


def run(source, database):
    db = sqlite3.connect(database)
    db.execute("CREATE TABLE IF NOT EXISTS items(value TEXT)")
    db.execute("CREATE TABLE IF NOT EXISTS progress(next_row INTEGER)")
    if not db.execute("SELECT 1 FROM progress").fetchone():
        db.execute("INSERT INTO progress VALUES (0)")
        db.commit()
    start, = db.execute("SELECT next_row FROM progress").fetchone()
    with open(source, newline="", encoding="utf-8") as stream:
        for index, (value,) in enumerate(csv.reader(stream)):
            if index < start:
                continue
            interrupt("before", index)
            db.execute("INSERT INTO items VALUES (?)", (value,))
            db.commit()
            interrupt("written", index)
            db.execute("UPDATE progress SET next_row = ?", (index + 1,))
            db.commit()
            interrupt("saved", index)
    db.close()


if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2])
