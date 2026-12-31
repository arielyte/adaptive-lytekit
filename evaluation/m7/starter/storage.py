"""SQLite activity queries."""


def page(db, account, start, end, last_id, ceiling, limit):
    lower = start.strftime("%Y-%m-%dT%H:%M:%SZ")
    upper = end.strftime("%Y-%m-%dT%H:%M:%SZ")
    if last_id is not None:
        lower = db.execute("SELECT occurred FROM events WHERE id = ?", (last_id,)).fetchone()[0]
    return db.execute("""
        SELECT id, occurred, detail FROM events
        WHERE account = ? AND id <= ? AND occurred >= ? AND occurred < ?
          AND (? IS NULL OR occurred > ?)
        ORDER BY occurred, id LIMIT ?
        """, (account, ceiling, lower, upper, last_id, lower, limit + 1)).fetchall()
