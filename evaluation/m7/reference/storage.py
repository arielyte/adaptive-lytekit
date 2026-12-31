"""SQLite activity queries."""


def page(db, account, start, end, last_id, ceiling, limit):
    params = [account, ceiling, int(start.timestamp()), int(end.timestamp())]
    resume = ""
    if last_id is not None:
        resume = """AND (unixepoch(occurred), id) >
                    (SELECT unixepoch(occurred), id FROM events WHERE id = ?)"""
        params.append(last_id)
    params.append(limit + 1)
    return db.execute(f"""
        SELECT id, occurred, detail FROM events
        WHERE account = ? AND id <= ? AND unixepoch(occurred) >= ? AND unixepoch(occurred) < ?
          {resume}
        ORDER BY unixepoch(occurred), id LIMIT ?
        """, params).fetchall()
