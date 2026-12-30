"""Persistent render jobs. Each dispatcher owns a separate SQLite connection."""
from dataclasses import dataclass
import sqlite3


@dataclass(frozen=True)
class Lease:
    job: str
    owner: str
    attempt: int


class Store:
    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.executescript("""
            CREATE TABLE IF NOT EXISTS jobs(
                job TEXT PRIMARY KEY, owner TEXT, attempt INTEGER NOT NULL DEFAULT 0,
                until INTEGER, result TEXT);
            CREATE TABLE IF NOT EXISTS outbox(
                job TEXT PRIMARY KEY, attempt INTEGER NOT NULL, result TEXT NOT NULL);
        """)

    def submit(self, job):
        with self.db:
            self.db.execute("INSERT OR IGNORE INTO jobs(job) VALUES (?)", (job,))

    def claim(self, job, owner, now, ttl):
        with self.db:
            changed = self.db.execute("""
                UPDATE jobs SET owner=?, until=?, attempt=attempt+1
                WHERE job=? AND result IS NULL AND (owner IS NULL OR until<=?)
            """, (owner, now + ttl, job, now))
            if changed.rowcount:
                return Lease(job, owner, self.read(job)[1])

    def read(self, job):
        return self.db.execute(
            "SELECT owner, attempt, until, result FROM jobs WHERE job=?", (job,)
        ).fetchone()

    def renew(self, lease, now, ttl):
        with self.db:
            return bool(self.db.execute("""
                UPDATE jobs SET until=? WHERE job=? AND owner=? AND result IS NULL
            """, (now + ttl, lease.job, lease.owner)).rowcount)

    def release(self, lease, now):
        with self.db:
            return bool(self.db.execute("""
                UPDATE jobs SET owner=NULL, until=NULL
                WHERE job=? AND owner=? AND result IS NULL
            """, (lease.job, lease.owner)).rowcount)

    def finish(self, lease, now, result):
        with self.db:
            changed = self.db.execute("""
                UPDATE jobs SET result=?, owner=NULL, until=NULL
                WHERE job=? AND owner=? AND result IS NULL
            """, (result, lease.job, lease.owner))
            if not changed.rowcount:
                return False
        with self.db:
            self.db.execute("INSERT INTO outbox VALUES (?, ?, ?)",
                            (lease.job, lease.attempt, result))
        return True
