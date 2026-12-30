import unittest
from download import download


class Preview(unittest.TestCase):
    def test_full(self):
        self.assertEqual(download("abc", '"a"'), (200, {"ETag": '"a"', "Content-Length": "3"}, b"abc"))

    def test_resume(self):
        self.assertEqual(download("abc", '"a"', "bytes=1-")[2], b"bc")

    def test_preview(self):
        self.assertEqual(download("éZ", '"a"', "bytes=1-1")[2], b"\xa9")
