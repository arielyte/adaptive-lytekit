"""Deterministic controls for the render-queue benchmark. No inference."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from evaluation.m2d import grade

ROOT = Path(__file__).resolve().parents[1] / "evaluation/m2d"
START = ROOT / "starter"


def run(folder, *args):
    return subprocess.run([sys.executable, "-B", *args], cwd=folder,
                          text=True, capture_output=True, timeout=20)


class RenderControls(unittest.TestCase):
    def test_frozen_inputs(self):
        for line in (ROOT / "frozen.sha256").read_text().splitlines():
            digest, name = line.split()
            # The completed trial pinned the toolkit as it existed at c4aaa74.
            path = ROOT / ("manifest-at-trial.json" if name == "../../lytekit.json" else name)
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest, name)

    def test_controls(self):
        broken = "delayed stale_callbacks restart expiry renewal release identity rollback"
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "candidate"
            shutil.copytree(START, work)
            self.check(work, broken, public=False)
            subprocess.run(["patch", "--batch", "--fuzz=0", "-p0", "-i", ROOT / "reference.patch"],
                           cwd=work, check=True, capture_output=True)
            self.check(work, "")
            fixed = (work / "queue_store.py").read_bytes()
            # Lease handling fixed everywhere, but publication still commits in two phases.
            marker = b'            self.db.execute("INSERT INTO outbox'
            self.assertEqual(fixed.count(marker), 1)
            (work / "queue_store.py").write_bytes(
                fixed.replace(marker, b"        with self.db:\n" + marker))
            self.check(work, "rollback")
            shutil.copyfile(START / "queue_store.py", work / "queue_store.py")
            self.check(work, broken, public=False)
            (work / "queue_store.py").write_bytes(fixed)
            shutil.copyfile(START / "dispatcher.py", work / "dispatcher.py")
            self.check(work, "delayed stale_callbacks release", public=False)

    def check(self, work, failed, public=True):
        smoke = run(work, "-m", "unittest", "-v")
        self.assertEqual(smoke.returncode, int(not public), smoke.stderr)
        self.assertIn("Ran 3 tests", smoke.stderr)
        if not public:
            self.assertIn("'partial.png' != 'page.png'", smoke.stderr)
        graded = run(work, "-I", str(ROOT / "grade.py"), str(work))
        self.assertEqual(graded.returncode, int(bool(failed)), graded.stderr)
        self.assertEqual(json.loads(graded.stdout), {
            "run": 12, "failed": failed.split(), "errors": 0, "skipped": 0,
            "passed": [name for name in grade.CASES if name not in failed.split()]},
            graded.stderr)

    def test_early_success_exit(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for name in ("dispatcher.py", "queue_store.py"):
                (folder / name).write_text("raise SystemExit(0)")
            graded = run(folder, "-I", str(ROOT / "grade.py"), str(folder))
            self.assertEqual(graded.stdout, "")
            self.assertEqual(graded.returncode, 1, graded.stderr)

    def test_incomplete_results(self):
        result = grade.Results()
        self.assertFalse(result.complete())
        for name in grade.CASES[:-1]:
            case = grade.Acceptance(name)
            result.startTest(case)
            result.addSuccess(case)
            result.stopTest(case)
        self.assertFalse(result.complete())
        last = grade.Acceptance(grade.CASES[-1])
        result.startTest(last)
        result.addSkip(last, "missing prerequisite")
        result.stopTest(last)
        self.assertTrue(result.wasSuccessful())
        self.assertFalse(result.complete())
