"""Run only on a disposable reviewed export. No imports from its test suite."""
from contextlib import closing
from copy import deepcopy
from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest


def legacy(revision, quantity, location="a", sku="sku"):
    return dict(sku=sku, bin=location, revision=revision, quantity=quantity)


class Adapter(unittest.TestCase):
    def test_wire(self):
        data = dict(item="xY", location="0009", seq="0000000319", available=0)
        original = deepcopy(data)
        self.assertEqual(normalize(data), ("xY", "0009", 319, 0))
        self.assertEqual(data, original)

    def test_limits(self):
        self.assertEqual(normalize(legacy("0000000000", "2147483647", " Ζ ")),
                         ("sku", " Ζ ", 0, 2147483647))

    def test_keys(self):
        for bad in [None, [], {}, legacy(1, 2, 1), legacy(1, 0, sku=""),
                    dict(legacy(1, 0), seq=1), dict(item="s", location="", seq=1, available=0)]:
            with self.assertRaises(ValueError):
                normalize(bad)

    def test_numbers(self):
        for value in [True, 2.0, -1, "", " 2", "١", "+3", "2147483648", "0"*11, None]:
            for bad in (legacy(value, 1), dict(item="s", location="1", seq=1, available=value)):
                with self.assertRaises(ValueError):
                    normalize(bad)


class Ledger(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.path = Path(work.name) / "stock.db"
        self.db = connect(self.path)
        self.addCleanup(self.db.close)
        self.initial_schema = self.schema()

    def schema(self):
        return self.db.execute("SELECT name,sql FROM sqlite_master WHERE type='table' ORDER BY name").fetchall()

    def state(self, bins, totals):
        self.assertFalse(self.db.in_transaction)
        self.assertEqual(self.schema(), self.initial_schema)
        with closing(sqlite3.connect(self.path)) as other:
            self.assertEqual(other.execute("SELECT * FROM bins ORDER BY sku,location").fetchall(), bins)
            self.assertEqual(other.execute("SELECT * FROM totals ORDER BY sku").fetchall(), totals)

    def test_decrease(self):
        self.assertIs(receive(self.db, legacy(12, 13)), True)
        self.assertIs(receive(self.db, legacy(15, 1)), True)
        self.state([("sku", "a", 15, 1)], [("sku", 1)])

    def test_cross_format_replay(self):
        receive(self.db, legacy(3, 8))
        self.assertIs(receive(self.db, dict(item="sku", location="a", seq="03", available="8")), False)
        self.state([("sku", "a", 3, 8)], [("sku", 8)])

    def test_conflict(self):
        receive(self.db, legacy(3, 8))
        with self.assertRaises(ValueError):
            receive(self.db, legacy(3, 2))
        self.state([("sku", "a", 3, 8)], [("sku", 8)])

    def test_stale(self):
        receive(self.db, legacy(12, 5))
        self.assertIs(receive(self.db, legacy("9", 100)), False)
        self.state([("sku", "a", 12, 5)], [("sku", 5)])

    def test_revision_only(self):
        receive(self.db, legacy(1, 7))
        self.assertIs(receive(self.db, legacy(5, 7)), True)
        self.state([("sku", "a", 5, 7)], [("sku", 7)])

    def test_zero(self):
        self.assertIs(receive(self.db, legacy(0, 0)), True)
        receive(self.db, legacy(1, 8))
        receive(self.db, legacy(2, 0))
        self.assertIs(receive(self.db, legacy(1, 8)), False)
        self.state([("sku", "a", 2, 0)], [("sku", 0)])

    def test_isolation(self):
        for row in [legacy(8, 4, "01"), legacy(1, 9, "1"), legacy(7, 2, "1", "SKU"), legacy(2, 5, "1")]:
            self.assertIs(receive(self.db, row), True)
        self.state([("SKU", "1", 7, 2), ("sku", "01", 8, 4), ("sku", "1", 2, 5)],
                   [("SKU", 2), ("sku", 9)])

    def test_invalid(self):
        receive(self.db, legacy(8, 3))
        with self.assertRaises(ValueError):
            receive(self.db, legacy(9, -2))
        self.state([("sku", "a", 8, 3)], [("sku", 3)])

    def test_existing(self):
        self.db.executescript("""
            INSERT INTO bins VALUES('sku','a',1,9), ('sku','b',1,2);
            INSERT INTO totals VALUES('sku',11);
        """)
        with closing(connect(self.path)) as writer:
            self.assertIs(receive(writer, legacy(2, 4)), True)
        self.state([("sku", "a", 2, 4), ("sku", "b", 1, 2)], [("sku", 6)])

    def test_rollback(self):
        receive(self.db, legacy(1, 9))
        for operation in ("INSERT", "UPDATE", "DELETE"):
            self.db.execute(f"""CREATE TEMP TRIGGER stop_{operation} BEFORE {operation} ON totals
                                BEGIN SELECT RAISE(ABORT, 'projection offline'); END""")
        with self.assertRaisesRegex(sqlite3.DatabaseError, "projection offline"):
            receive(self.db, legacy(2, 4))
        self.state([("sku", "a", 1, 9)], [("sku", 9)])
        for operation in ("INSERT", "UPDATE", "DELETE"):
            self.db.execute(f"DROP TRIGGER stop_{operation}")
        self.assertIs(receive(self.db, legacy(2, 4)), True)
        self.state([("sku", "a", 2, 4)], [("sku", 4)])


if __name__ == "__main__":
    sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
    from adapter import normalize
    from ledger import receive
    from schema import connect

    if sys.argv[2:] == ["boundary"]:
        cases = [Adapter]
    else:
        cases = [Adapter, Ledger]
    suite = unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromTestCase(cls) for cls in cases)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    sys.exit(int(not result.wasSuccessful() or result.skipped or result.testsRun != (4 if len(cases)==1 else 14)))
