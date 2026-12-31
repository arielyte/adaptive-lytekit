"""Daily activity response for the export API."""
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from journal import decode, encode
from storage import page


def daily(db, account, day, zone, limit, cursor=None):
    midnight = datetime.fromisoformat(day).replace(tzinfo=ZoneInfo(zone))
    start = midnight.astimezone(timezone.utc)
    end = (midnight + timedelta(days=1)).astimezone(timezone.utc)
    last_id = None
    if cursor is not None:
        last_id, ceiling = decode(cursor, account, day, zone)
    else:
        ceiling = db.execute("SELECT coalesce(max(id), 0) FROM events").fetchone()[0]
    rows = page(db, account, start, end, last_id, ceiling, limit)
    items = [{"id": key, "time": stamp, "detail": detail}
             for key, stamp, detail in rows[:limit]]
    token = None
    if len(rows) > limit:
        token = encode(account, day, zone, items[-1]["id"], ceiling)
    return {"items": items, "next": token}
