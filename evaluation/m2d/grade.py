"""Parent only. Run on a reviewed two-module export with Python -I."""
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest

CASES = """normal failover delayed stale_callbacks restart expiry renewal release
identity rollback terminal legacy""".split()


class Acceptance(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "jobs"
        self.store = self.open_store()
        self.store.submit("art")
        self.worker = Dispatcher(self.store, "slot")

    def open_store(self):
        store = Store(self.path)
        self.addCleanup(store.db.close)
        return store

    def snapshot(self):
        with sqlite3.connect(self.path) as db:
            return [db.execute(f"SELECT * FROM {table} ORDER BY job").fetchall()
                    for table in ("jobs", "outbox")]

    def rejected(self, operation, *args):
        before = self.snapshot()
        self.assertIs(operation(*args), False)
        self.assertEqual(self.snapshot(), before)
        self.assertFalse(self.store.db.in_transaction)

    def published(self, attempt, result):
        self.assertEqual(self.snapshot(), [
            [("art", None, attempt, None, result)], [("art", attempt, result)]])

    def normal(self):
        self.assertIsNone(self.worker.start("missing", 0, 4))
        run = self.worker.start("art", 0, 4)
        self.assertIsInstance(run, Callbacks)
        self.assertIsNone(self.worker.start("art", 1, 4))
        self.assertIs(run.heartbeat(2, 5), True)
        self.assertIs(run.rendered(6, "full"), True)
        self.published(1, "full")

    def failover(self):
        old = self.worker.start("art", 1, 3)
        new = Dispatcher(self.open_store(), "other").start("art", 4, 5)
        self.rejected(old.rendered, 5, "partial")
        self.assertIs(new.rendered(6, "full"), True)
        self.published(2, "full")

    def delayed(self):
        old = self.worker.start("art", 1, 3)
        new = self.worker.start("art", 4, 5)
        self.rejected(old.rendered, 5, "partial")
        self.assertIs(new.rendered(6, "full"), True)
        self.published(2, "full")

    def stale_callbacks(self):
        old = self.worker.start("art", 1, 3)
        new = self.worker.start("art", 4, 5)
        self.rejected(old.heartbeat, 5, 99)
        self.rejected(old.failed, 6)
        self.assertIs(new.heartbeat(7, 4), True)
        self.assertEqual(self.store.read("art"), ("slot", 2, 11, None))

    def restart(self):
        old = self.store.claim("art", "slot", 1, 3)
        self.store.db.close()
        self.store = self.open_store()
        new = self.store.claim("art", "slot", 4, 8)
        self.assertEqual(new, Lease("art", "slot", 2))
        self.rejected(self.store.finish, old, 5, "late")
        self.rejected(self.store.renew, old, 6, 100)
        self.rejected(self.store.release, old, 7)
        self.assertIs(self.store.finish(new, 8, "ok"), True)
        self.published(2, "ok")

    def expiry(self):
        run = self.worker.start("art", 1, 3)
        self.rejected(run.heartbeat, 4, 8)
        self.rejected(run.failed, 4)
        self.rejected(run.rendered, 4, "late")
        self.rejected(run.rendered, 8, "later")
        self.assertEqual(self.store.claim("art", "slot", 8, 1), Lease("art", "slot", 2))

    def renewal(self):
        run = self.worker.start("art", 1, 20)
        self.assertIs(run.heartbeat(3, 1), True)
        self.assertEqual(self.open_store().read("art"), ("slot", 1, 21, None))
        self.assertIsNone(self.open_store().claim("art", "other", 20, 4))
        self.assertIs(run.heartbeat(20, 9), True)
        self.assertEqual(self.store.read("art"), ("slot", 1, 29, None))

    def release(self):
        run = self.worker.start("art", 1, 20)
        self.assertIs(run.failed(2), True)
        self.assertEqual(self.open_store().read("art"), (None, 1, None, None))
        self.rejected(run.failed, 2)
        new = self.worker.start("art", 2, 5)
        self.rejected(run.failed, 3)
        self.assertIs(new.rendered(4, "ok"), True)
        self.published(2, "ok")

    def identity(self):
        self.store.submit("other")
        a = self.store.claim("art", "slot", 0, 9)
        b = self.store.claim("other", "slot", 0, 9)
        for bad in (Lease("art", "wrong", 1), Lease("art", "slot", 9)):
            self.rejected(self.store.renew, bad, 1, 99)
            self.rejected(self.store.release, bad, 1)
            self.rejected(self.store.finish, bad, 1, "bad")
        self.assertIs(self.store.finish(b, 2, "same"), True)
        self.assertIs(self.store.finish(a, 2, "same"), True)
        self.assertEqual(self.snapshot()[1], [("art", 1, "same"), ("other", 1, "same")])

    def rollback(self):
        lease = self.store.claim("art", "slot", 0, 9)
        db = self.store.db
        db.execute("""CREATE TRIGGER offline BEFORE INSERT ON outbox
                      BEGIN SELECT RAISE(ABORT, 'outbox offline'); END""")
        before = self.snapshot()
        with self.assertRaisesRegex(sqlite3.IntegrityError, "outbox offline"):
            self.store.finish(lease, 1, "ok")
        self.assertFalse(db.in_transaction)
        self.assertEqual(self.snapshot(), before)
        db.execute("DROP TRIGGER offline")
        self.assertIs(self.store.finish(lease, 2, "ok"), True)
        self.published(1, "ok")

    def terminal(self):
        run = self.worker.start("art", 1, 6)
        self.assertIs(run.rendered(2, ""), True)
        self.rejected(run.rendered, 3, "replacement")
        self.rejected(run.failed, 3)
        self.rejected(run.heartbeat, 4, 9)
        reopened = self.open_store()
        reopened.submit("art")
        self.assertIsNone(reopened.claim("art", "slot", 100, 1))
        self.published(1, "")

    def legacy(self):
        self.path = self.path.with_name("legacy")
        with sqlite3.connect(self.path) as db:
            db.executescript("""
                CREATE TABLE jobs(job TEXT PRIMARY KEY, owner TEXT,
                    attempt INTEGER NOT NULL DEFAULT 0, until INTEGER, result TEXT);
                CREATE TABLE outbox(job TEXT PRIMARY KEY, attempt INTEGER NOT NULL,
                    result TEXT NOT NULL);
                INSERT INTO jobs VALUES ('art','slot',41,99,NULL);
            """)
            schema = db.execute("SELECT sql FROM sqlite_master ORDER BY name").fetchall()
        s = self.open_store()
        self.assertIsNone(s.claim(job="art", owner="slot", now=98, ttl=1))
        lease = s.claim(job="art", owner="slot", now=99, ttl=4)
        self.assertEqual(lease, Lease(job="art", owner="slot", attempt=42))
        self.assertIs(s.finish(lease=lease, now=100, result="a'π"), True)
        self.published(42, "a'π")
        self.assertEqual(s.db.execute("SELECT sql FROM sqlite_master ORDER BY name").fetchall(), schema)


class Results(unittest.TestResult):
    def __init__(self):
        super().__init__()
        self.passed = []

    def addSuccess(self, test):
        self.passed.append(test.id().split(".")[-1])

    def complete(self):
        return (self.testsRun == len(CASES) and self.passed == CASES and self.wasSuccessful()
                and not (self.skipped or self.expectedFailures or self.unexpectedSuccesses))


def accepted(process):
    """An early clean exit, empty output or a partial result cannot grant acceptance."""
    try:
        report = json.loads(process.stdout)
    except ValueError:
        return False
    return (process.returncode == 0 and not process.stderr and
            report == dict(passed=CASES, run=len(CASES), failed=[], skipped=0, errors=0))


if __name__ == "__main__" and len(sys.argv) == 2:
    directory = Path(sys.argv[1]).resolve()
    inputs = [directory / name for name in ("queue_store.py", "dispatcher.py")]
    before = [p.read_bytes() for p in inputs]
    with tempfile.TemporaryDirectory() as scratch:
        child = subprocess.run([sys.executable, "-IB", str(Path(__file__).resolve()),
                                "--check", str(directory)], cwd=scratch, text=True,
                               capture_output=True, timeout=15)
    sys.stdout.write(child.stdout)
    sys.stderr.write(child.stderr)
    sys.exit(0 if accepted(child) and before == [p.read_bytes() for p in inputs] else 1)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] != "--check":
        sys.exit("usage: python3 -IB grade.py REVIEWED_EXPORT")
    sys.path.insert(0, str(Path(sys.argv[2]).resolve()))
    from queue_store import Lease, Store
    from dispatcher import Callbacks, Dispatcher

    result = Results()
    unittest.TestSuite(Acceptance(name) for name in CASES).run(result)
    for test, trace in result.failures + result.errors:
        print(test.id(), trace, file=sys.stderr)
    print(json.dumps(dict(passed=result.passed, run=result.testsRun,
                          failed=[test.id().split(".")[-1] for test, _ in result.failures],
                          skipped=len(result.skipped), errors=len(result.errors))))
    sys.exit(0 if result.complete() else 1)
