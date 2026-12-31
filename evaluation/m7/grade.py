"""Parent-only behavioral checks on an inspected disposable candidate."""
from contextlib import closing
from datetime import datetime, timezone
import json
from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest
from zoneinfo import ZoneInfo


def expected(entries, day, zone):
    selected = []
    for key, (account, stamp, detail) in enumerate(entries, 1):
        instant = datetime.fromisoformat(stamp.replace("Z", "+00:00")).astimezone(timezone.utc)
        if account == "blue" and instant.astimezone(ZoneInfo(zone)).date().isoformat() == day:
            selected.append((instant, key, stamp, detail))
    return [{"id": key, "time": stamp, "detail": detail}
            for _, key, stamp, detail in sorted(selected)]


DAY = "2025-01-10"
NY = "America/New_York"


def events(*times):
    return [("blue", stamp, "↻") for stamp in times]


class Export(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "legacy.sqlite"

    def seed(self, entries):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("CREATE TABLE IF NOT EXISTS events "
                       "(id INTEGER PRIMARY KEY, account TEXT, occurred TEXT, detail TEXT)")
            db.executemany("INSERT INTO events(account, occurred, detail) VALUES (?,?,?)", entries)

    def read(self, limit, token=None, day=DAY, zone="UTC"):
        with closing(sqlite3.connect(self.path)) as db:
            db.execute("PRAGMA query_only = ON")
            return daily(db, "blue", day, zone, limit, token)

    def walk(self, entries, day=DAY, zone="UTC", limit=2):
        self.seed(entries)
        wanted = expected(entries, day, zone)
        token = None
        for index in range(0, max(1, len(wanted)), limit):
            portion = wanted[index:index + limit]
            result = self.read(limit, token, day, zone)
            self.assertEqual(set(result), {"items", "next"})
            self.assertEqual(result["items"], portion)
            token = result["next"]
            if index + limit < len(wanted):
                self.assertEqual(json.loads(token), ["blue", day, zone, portion[-1]["id"], len(entries)])
            else:
                self.assertIsNone(token)

    def test_utc_end_exclusive(self):
        self.walk(events("2025-01-09T23:59:59Z", "2025-01-10T00:00:00Z",
                         "2025-01-10T23:59:59Z", "2025-01-11T00:00:00Z"))

    def test_spring_short_day(self):
        self.walk(events("2025-03-09T05:00:00Z", "2025-03-10T03:59:59Z",
                         "2025-03-10T04:00:00Z"), "2025-03-09", NY)

    def test_autumn_long_day(self):
        self.walk(events("2025-11-02T04:00:00Z", "2025-11-03T04:59:59Z",
                         "2025-11-03T05:00:00Z"), "2025-11-02", NY)

    def test_repeated_wall_time(self):
        self.walk(events("2025-10-26T02:15:00+01:00", "2025-10-26T02:15:00+02:00"),
                  "2025-10-26", "Europe/Berlin", 1)

    def test_fractional_zone(self):
        self.walk(events("2025-01-09T18:14:59Z", "2025-01-09T18:15:00Z",
                         "2025-01-10T18:15:00Z"), zone="Asia/Kathmandu")

    def test_mixed_offset_membership(self):
        self.walk(events("2025-01-09T22:00:00-03:00", "2025-01-11T01:00:00+02:00",
                         "2025-01-10T23:15:00-01:00", "2025-01-10T00:00:00+00:00"))

    def test_instant_order_across_pages(self):
        self.walk(events("2025-01-10T15:00:00+06:00", "2025-01-10T11:00:00Z",
                         "2025-01-10T08:00:00-02:00"), limit=1)

    def test_identical_rows(self):
        self.walk(events(*(["2025-01-10T11:00:00Z"] * 11)), limit=3)

    def test_same_instant_different_text(self):
        self.walk(events("2025-01-10T12:00:00+01:00", "2025-01-10T11:00:00Z",
                         "2025-01-10T10:00:00-01:00"), limit=1)

    def test_backfill_id_order(self):
        self.walk(events("2025-01-10T15:00:00Z", "2025-01-10T11:00:00Z",
                         "2025-01-10T12:00:00Z", "2025-01-10T10:00:00Z"), limit=1)

    def test_account_scope_and_global_ceiling(self):
        rows = events("2025-01-10T03:00:00Z", "2025-01-10T14:00:00Z")
        rows.insert(1, ("green", "2025-01-10T09:00:00Z", "other"))
        rows.append(("green", "2025-01-11T14:00:00Z", "other"))
        self.walk(rows, limit=1)

    def test_empty_and_exact_page(self):
        self.walk([("green", "2025-01-10T03:00:00Z", "other")])
        self.path = self.path.with_name("exact.sqlite")
        self.walk([("blue", "2025-01-10T03:00:00Z", ""), ("blue", "2025-01-10T03:01:00Z", "x\ny")])

    def test_replay_after_appends(self):
        rows = events("2025-01-10T11:00:00Z", "2025-01-10T15:00:00Z", "2025-01-10T17:00:00Z")
        self.seed(rows)
        token = self.read(1)["next"]
        original = self.read(2, token)
        self.assertEqual(original, {"items": expected(rows, DAY, "UTC")[1:], "next": None})
        extra = events("2025-01-10T12:00:00Z", "2025-01-10T10:00:00Z", "2025-01-10T19:00:00Z")
        self.seed(extra)
        self.assertEqual(self.read(2, token), original)
        self.assertEqual(self.read(10), {"items": expected(rows + extra, DAY, "UTC"), "next": None})

    def test_legacy_token_and_limit_change(self):
        rows = events(*[f"2025-01-10T{hour}:00:00Z" for hour in range(10, 16)])
        self.seed(rows + events("2025-01-10T13:30:00Z"))
        token = '["blue","2025-01-10","UTC",2,6]'
        result = self.read(1, token)
        self.assertEqual(result["items"], expected(rows, DAY, "UTC")[2:3])
        self.assertEqual(json.loads(result["next"]), ["blue", DAY, "UTC", 3, 6])
        self.assertEqual(self.read(4, result["next"]), {"items": expected(rows, DAY, "UTC")[3:], "next": None})

    def test_reject_wrong_scope(self):
        self.seed(events("2025-01-10T09:00:00Z"))
        for token in ('["green","2025-01-10","UTC",1,1]', '["blue","2025-01-10","Asia/Kathmandu",1,1]',
                      '["blue","2025-01-11","UTC",1,1]', '[]', 'bad', ''):
            with self.assertRaises(ValueError):
                self.read(1, token)


if __name__ == "__main__":
    sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
    from feed import daily

    suite = unittest.defaultTestLoader.loadTestsFromTestCase(Export)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if result.testsRun != 15 or result.skipped or not result.wasSuccessful():
        sys.exit(1)
