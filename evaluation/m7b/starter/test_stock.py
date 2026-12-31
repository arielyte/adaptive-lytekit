from contextlib import closing
import unittest

from adapter import normalize
from ledger import receive
from schema import connect


class Adapter(unittest.TestCase):
    def test_identifiers_and_scanner(self):
        self.assertEqual(normalize(dict(item="cap", location="01", seq="003", available="2")),
                         ("cap", "01", 3, 2))
        self.assertEqual(normalize(dict(sku="A", bin="01", revision=1, quantity="0")),
                         ("A", "01", 1, 0))

    def test_bad_quantity(self):
        with self.assertRaises(ValueError):
            normalize(dict(sku="cap", bin="2", revision=0, quantity=True))


class Inventory(unittest.TestCase):
    def test_initial_and_retry(self):
        with closing(connect(":memory:")) as db:
            message = dict(sku="cap", bin="1", revision=1, quantity=9)
            self.assertIs(receive(db, message), True)
            self.assertIs(receive(db, message), False)
            self.assertEqual(db.execute("SELECT quantity FROM totals").fetchone(), (9,))
