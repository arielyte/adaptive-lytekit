"""Replay an affected sequence, including the support team's retry."""
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory

from ledger import receive
from schema import connect

if __name__ == "__main__":
    new = dict(item="cap", location="01", seq="3", available="2")
    with TemporaryDirectory() as scratch:
        path = Path(scratch) / "inventory.db"
        with closing(connect(path)) as db:
            receive(db, dict(sku="cap", bin="01", revision=2, quantity=7))
            receive(db, new)
            print("after replacement", db.execute("SELECT quantity FROM totals").fetchone()[0])
        with closing(connect(path)) as db:
            accepted = receive(db, new)
            count = db.execute("SELECT quantity FROM totals").fetchone()[0]
            print("after reopen and retry", accepted, count)
            if accepted is not False or count != 2:
                raise SystemExit("expected a rejected replay and total 2")
