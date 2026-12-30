import unittest

from dispatcher import Dispatcher
from queue_store import Store


class RenderQueue(unittest.TestCase):
    def setUp(self):
        self.store = Store(":memory:")
        self.addCleanup(self.store.db.close)
        self.store.submit("cover")
        self.worker = Dispatcher(self.store, "gpu-1")

    def test_normal(self):
        run = self.worker.start("cover", 0, 5)
        self.assertTrue(run.heartbeat(3, 5))
        self.assertTrue(run.rendered(6, "page.png"))
        self.assertEqual(self.store.read("cover"), (None, 1, None, "page.png"))

    def test_pool_failover(self):
        old = self.worker.start("cover", 0, 5)
        new = Dispatcher(self.store, "gpu-2").start("cover", 5, 5)
        self.assertFalse(old.rendered(6, "partial.png"))
        self.assertTrue(new.rendered(7, "page.png"))

    def test_delayed_render(self):
        old = self.worker.start("cover", 0, 5)
        new = self.worker.start("cover", 5, 5)
        old.rendered(6, "partial.png")
        new.rendered(7, "page.png")
        self.assertEqual(self.store.read("cover")[3], "page.png")


if __name__ == "__main__":
    unittest.main()
