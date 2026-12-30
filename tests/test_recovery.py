"""Resume a synthetic handoff using a parent-owned acceptance suite."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from tools import records

ROOT = Path(__file__).resolve().parents[1]
CHECKPOINT = ROOT / "skills/adaptive-execution-controller/references/task.json"
GRADER = ROOT / "evaluation/check.py"
STARTER = ROOT / "evaluation/importer.py"
GRADER_HASH = "bf09c02dfd98211f146e43a32e58bce0a2b76b3ed83baeabc974fb36c30f37e8"


def fingerprint(path):
    return sha256(path.read_bytes()).hexdigest()


def reference(source):
    # Row and cursor become durable together.
    old = '            db.commit()\n            interrupt("written", index)'
    if source.count(old) != 1:
        raise ValueError("unexpected starter")
    return source.replace(old, '            interrupt("written", index)')


class Recovery(unittest.TestCase):
    def setUp(self):
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.candidate = Path(workspace.name) / "importer.py"
        self.candidate.write_bytes(STARTER.read_bytes())

    def grade(self):
        self.assertEqual(fingerprint(GRADER), GRADER_HASH)
        result = subprocess.run(
            [sys.executable, "-I", str(GRADER), str(self.candidate)],
            capture_output=True, text=True, timeout=45,
        )
        self.assertEqual(fingerprint(GRADER), GRADER_HASH)
        self.assertEqual(result.stderr, "")
        return result

    def resume(self, checkpoint):
        return subprocess.run(
            [sys.executable, "-B", "-m", "evaluation.resume", str(self.candidate),
             "--checkpoint", str(checkpoint)],
            cwd=ROOT, capture_output=True, text=True, timeout=50,
        )

    def test_continue_from_saved_record(self):
        plan = records.read(CHECKPOINT)
        self.assertEqual(plan["snapshot"], fingerprint(self.candidate))
        self.assertIn("transaction", plan["next_action"])
        before = self.resume(CHECKPOINT)
        self.assertEqual(before.returncode, 1)
        saved = self.candidate.parent / "checkpoint.json"
        saved.write_text(before.stdout)
        interrupted = records.read(saved)
        self.assertEqual(interrupted["state"], "4/7 passed")
        self.assertEqual(interrupted["outstanding"], ["written", "recovery", "last"])
        observation = interrupted["evidence"]["restart"]["output"]
        self.assertIn("'plum,red', 'plum,red'", observation)
        self.assertIn("recovery written:0", observation)

        self.candidate.write_text(reference(self.candidate.read_text()))
        snapshot = fingerprint(self.candidate)
        self.assertIn("stale task revision or snapshot", list(records.gaps(interrupted, "fixture-v1", snapshot)))
        after = self.resume(saved)
        self.assertEqual(after.returncode, 0, after.stderr)
        completed = self.candidate.parent / "completed.json"
        completed.write_text(after.stdout)
        task = records.read(completed)
        self.assertEqual(task["state"], "7/7 passed")
        self.assertIn("4/7 passed", task["attempts"][-1])
        self.assertEqual(list(records.gaps(task, "fixture-v1", snapshot, plan)), [])

    def test_changed_checkpoint_rejected(self):
        saved = self.candidate.parent / "checkpoint.json"
        saved.write_text(CHECKPOINT.read_text().replace("recovery pass", "reference pass"))
        result = self.resume(saved)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unexpected fixture checks", result.stderr)
        self.assertEqual(result.stdout, "")

    def test_faulty_value_deduplication_loses_real_rows(self):
        good = reference(STARTER.read_text())
        mutant = good.replace("INSERT INTO items VALUES (?)",
                              "INSERT INTO items SELECT ?1 WHERE NOT EXISTS (SELECT 1 FROM items WHERE value=?1)")
        self.assertNotEqual(good, mutant)
        self.candidate.write_text(mutant)
        result = self.grade()
        self.assertEqual(result.returncode, 1)
        self.assertIn("reference none persisted ['pear', 'plum,red', 'fig'", result.stdout)
        self.assertIn("expected prefix 5", result.stdout)

    def test_disabled_interruption_cannot_pass(self):
        candidate = reference(STARTER.read_text()).replace("os._exit(73)", "return")
        self.candidate.write_text(candidate)
        result = self.grade()
        self.assertEqual(result.returncode, 1)
        self.assertIn("written:1 exit 0, expected 73", result.stdout)
