from app.cache import NoticeCache
from app.catalog import Catalog
from app.view import notice

catalog = Catalog({"ready": {"en": "Ready", "fr": "Prêt"}})
assert notice(catalog, NoticeCache(), "ready", "en") == "Ready"
assert notice(catalog, NoticeCache(), "ready", "fr") == "Prêt"
print("cold-locale smoke passed")
