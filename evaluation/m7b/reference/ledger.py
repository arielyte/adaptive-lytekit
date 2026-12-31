from adapter import normalize


def receive(db, message):
    sku, location, revision, quantity = normalize(message)
    with db:
        old = db.execute("SELECT revision, quantity FROM bins WHERE sku=? AND location=?",
                         (sku, location)).fetchone()
        if old and revision <= old[0]:
            if revision == old[0] and quantity != old[1]:
                raise ValueError("conflicting snapshot")
            return False
        db.execute("INSERT OR REPLACE INTO bins VALUES (?, ?, ?, ?)",
                   (sku, location, revision, quantity))
        if old:
            db.execute("UPDATE totals SET quantity=quantity+? WHERE sku=?",
                       (quantity - old[1], sku))
        else:
            db.execute("""INSERT INTO totals VALUES (?, ?)
                          ON CONFLICT(sku) DO UPDATE SET quantity=quantity+excluded.quantity""",
                       (sku, quantity))
    return True
