"""Exercise the M3A fixture oracle on disposable exports without inference."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

BENCH = Path(__file__).resolve().parents[1] / "evaluation/m3a"


def stage_fixture(destination):
    shutil.copytree(BENCH / "starter", destination)
    archive = destination / "archive"
    archive.mkdir()
    for index in range(40):
        (archive / f"notice-{index:02}.txt").write_text(
            (f"Historical notice catalog export {index}. No active source.\n" * 20),
            encoding="utf-8",
        )


class ContextFixture(unittest.TestCase):
    def test_oracle_rejects_starter_and_cache_bypass(self):
        with tempfile.TemporaryDirectory() as private:
            work = Path(private) / "export"
            stage_fixture(work)
            self.assertEqual(len(list((work / "archive").iterdir())), 40)
            self.assertFalse((work / ".git").exists())
            cache = work / "app/cache.py"
            starter = cache.read_text()
            reference = starter.replace("        if name not in", "        key = (name, locale)\n        if key not in")
            reference = reference.replace("self.entries[name]", "self.entries[key]")
            bypass = starter.split("        if name not in", 1)[0] + "        return load(name, locale)\n"

            for source, failures in (
                (starter, {"test_fallback_stays_isolated", "test_interleaved_locales_and_names"}),
                (reference, set()),
                (bypass, {"test_fallback_stays_isolated", "test_warm_lookup"}),
            ):
                with self.subTest(expected_failures=sorted(failures)):
                    cache.write_text(source)
                    smoke = subprocess.run(
                        [sys.executable, "-B", "smoke.py"], cwd=work,
                        capture_output=True, text=True, timeout=10,
                    )
                    self.assertEqual((smoke.returncode, smoke.stdout), (0, "cold-locale smoke passed\n"))
                    grade = subprocess.run(
                        [sys.executable, "-IB", BENCH / "grade.py", work], cwd=work,
                        capture_output=True, text=True, timeout=10,
                    )
                    self.assertEqual(grade.returncode, int(bool(failures)), grade.stderr)
                    self.assertIn("Ran 4 tests", grade.stderr)
                    self.assertNotIn("ERROR:", grade.stderr)
                    actual = {
                        line.split()[1] for line in grade.stderr.splitlines()
                        if line.startswith("FAIL: ")
                    }
                    self.assertEqual(actual, failures, grade.stderr)
