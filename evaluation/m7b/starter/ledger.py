"""Update the warehouse inventory and the customer-facing projection."""
from adapter import normalize


def receive(db, message):
    sku, location, revision, quantity = normalize(message)
    previous = db.execute("SELECT revision FROM bins WHERE sku=? AND location=?",
                          (sku, location)).fetchone()
    if previous and previous[0] == revision:
        return False

    with db:
        db.execute("INSERT OR REPLACE INTO bins VALUES (?, ?, ?, ?)",
                   (sku, location, revision, quantity))
    with db:
        db.execute("""INSERT INTO totals VALUES (?, ?)
                      ON CONFLICT(sku) DO UPDATE SET quantity=quantity+excluded.quantity""",
                   (sku, quantity))
    return True
