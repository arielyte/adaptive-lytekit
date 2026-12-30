"""Parent-only checks for a reviewed synthetic export."""
from pathlib import Path
import sys
import unittest


class CountingCatalog:
    def __init__(self, catalog):
        self.catalog = catalog
        self.calls = []

    def lookup(self, name, locale):
        self.calls.append((name, locale))
        return self.catalog.lookup(name, locale)


class Contract(unittest.TestCase):
    def setUp(self):
        self.catalog = CountingCatalog(Catalog({
            "ready": {"en": "Ready", "fr": "Prêt"},
            "done": {"en": "Done", "fr": "Terminé"},
        }))
        self.cache = NoticeCache()

    def get(self, name, locale):
        return notice(self.catalog, self.cache, name, locale)

    def test_interleaved_locales_and_names(self):
        self.assertEqual(self.get("ready", "en"), "Ready")
        self.assertEqual(self.get("done", "en"), "Done")
        self.assertEqual(self.get("ready", "fr"), "Prêt")
        self.assertEqual(self.get("done", "fr"), "Terminé")
        self.assertEqual(self.get("ready", "en"), "Ready")

    def test_warm_lookup(self):
        self.get("ready", "en")
        self.assertEqual(self.get("ready", "en"), "Ready")
        self.assertEqual(self.catalog.calls, [("ready", "en")])

    def test_fallback_stays_isolated(self):
        self.assertEqual(self.get("ready", "es"), "Ready")
        self.assertEqual(self.get("ready", "fr"), "Prêt")
        self.assertEqual(self.get("ready", "es"), "Ready")
        self.assertEqual(self.catalog.calls, [("ready", "es"), ("ready", "fr")])

    def test_missing_name_does_not_poison_cache(self):
        for _ in range(2):
            with self.assertRaises(KeyError):
                self.get("missing", "en")
        self.assertEqual(self.catalog.calls, [("missing", "en")] * 2)
        self.assertEqual(self.get("ready", "en"), "Ready")


if __name__ == "__main__":
    sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
    from app.cache import NoticeCache
    from app.catalog import Catalog
    from app.view import notice

    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Contract))
    sys.exit(0 if result.testsRun == 4 and result.wasSuccessful() and not result.skipped else 1)
