import unittest

from feed import daily
from journal import append, connect


class DailyExport(unittest.TestCase):
    def setUp(self):
        self.db = connect(":memory:")
        self.addCleanup(self.db.close)
        self.scope = (self.db, "one", "2025-01-10", "UTC")

    def test_empty(self):
        self.assertEqual(daily(*self.scope, 2), {"items": [], "next": None})

    def test_two_pages(self):
        for account, hour in (("one", 9), ("other", 10), ("one", 11)):
            append(self.db, account, f"2025-01-10T{hour:02}:00:00Z", "visit")
        first = daily(*self.scope, 1)
        self.assertEqual(first["items"], [{"id": 1, "time": "2025-01-10T09:00:00Z", "detail": "visit"}])
        last = daily(*self.scope, 1, first["next"])
        self.assertEqual(last["items"][0]["id"], 3)
        self.assertIsNone(last["next"])

    def test_invalid_cursor(self):
        with self.assertRaises(ValueError):
            daily(*self.scope, 1, "bad")
