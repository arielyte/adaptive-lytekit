import contextlib
from copy import deepcopy
import io
from pathlib import Path
import tempfile
import unittest

from tools import records

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "skills/adaptive-execution-controller/references/task.json"
EXPERIENCE = ROOT / "references/recovery-example.json"


class Evidence(unittest.TestCase):
    def setUp(self):
        self.plan = records.read(EXAMPLE)
        self.record = deepcopy(self.plan)
        self.record.update(outstanding=[], state="synthetic success")
        for name, check in self.plan["checks"].items():
            self.record["evidence"][name] = dict(
                self.plan["evidence"]["restart"], exit_code=0, status="pass",
                failed=0, output=check["signal"] + "\n7/7 passed",
            )

    def gaps(self):
        return list(records.gaps(self.record, self.plan["revision"], self.plan["snapshot"], self.plan))

    def test_success_then_missing_evidence(self):
        self.assertEqual(self.gaps(), [])
        del self.record["evidence"]["restart"]
        self.assertIn("restart: missing evidence", self.gaps())

    def test_missing_check_definition(self):
        del self.record["checks"]["compatibility"]
        with self.assertRaisesRegex(ValueError, "missing check"):
            self.gaps()

    def test_partial_checkpoint_is_valid_but_incomplete(self):
        self.record = self.plan
        self.assertIn("restart: failed, skipped or unexecuted", self.gaps())

    def test_false_success(self):
        original = self.record["evidence"]["restart"]
        for field, value in [
            ("exit_code", 1), ("exit_code", None), ("executed", 0), ("skipped", 1),
            ("failed", 1), ("status", "blocked"), ("status", "skipped"), ("status", "fail"),
            ("level", "unit"), ("environment", "local-stub"), ("revision", "old"),
            ("snapshot", "earlier edit"), ("output", ""), ("output", "success"),
            ("output", "recovery pass skipped"), ("output", "recovery pass\n0 tests"),
            ("output", "recovery pass\n4/7 passed. More output follows."),
            ("output", "recovery pass\n1 failed"), ("output", "recovery pass\ndry run"),
            ("output", "recovery pass\nFAILED (failures=1)"),
        ]:
            with self.subTest(field=field, value=value):
                self.record["evidence"]["restart"] = {**original, field: value}
                self.assertTrue(self.gaps())

    def test_higher_claim_and_changed_matrix(self):
        self.record["checks"]["restart"]["level"] = "deployed"
        self.assertIn("restart: level mismatch", self.gaps())
        self.record["evidence"]["restart"]["level"] = "deployed"
        self.assertIn("changed plan: checks", self.gaps())

    def test_stale_but_internally_consistent(self):
        self.assertIn("stale task revision or snapshot", list(records.gaps(self.record, "new", "new")))

    def test_malformed(self):
        for field, value in [("format", "unknown"), ("approvals", []), ("next_action", "")]:
            with self.assertRaises(ValueError):
                records.task({**self.record, field: value})
        bad = self.record["evidence"]["restart"]
        bad["exit_code"] = False
        with self.assertRaises(ValueError):
            records.task(self.record)


class CheckpointProduction(unittest.TestCase):
    def setUp(self):
        self.checkpoint = records.read(EXAMPLE)

    def test_attempt_objects_rejected(self):
        self.checkpoint["attempts"] = [{"command": "python3 check.py importer.py", "exit_code": 1}]
        with self.assertRaisesRegex(ValueError, "^invalid attempts$"):
            records.task(self.checkpoint)

    def test_evidence_requires_planned_check_ids(self):
        for key in ("grader_stdout", "importer_sha256", "source_locations"):
            with self.subTest(key=key):
                self.checkpoint["evidence"] = {key: {}}
                with self.assertRaisesRegex(ValueError, "^unexpected evidence$"):
                    records.task(self.checkpoint)

    def test_corrected_record_preserves_observation_and_limitation(self):
        run = self.checkpoint["evidence"]["restart"]
        self.checkpoint["attempts"] = [
            "The uninterrupted import passed. It never exercised the write-before-cursor crash boundary."
        ]
        self.checkpoint["findings"] = ["At written:1 two rows were durable with cursor 1. Restart replayed a row."]
        run["output"] = "reference pass\nwritten failed after replay\n4/7 passed"
        records.task(self.checkpoint)
        for field in ("revision", "snapshot", "environment", "command"):
            with self.subTest(field=field):
                broken = deepcopy(self.checkpoint)
                del broken["evidence"]["restart"][field]
                with self.assertRaisesRegex(ValueError, f"missing or empty {field}"):
                    records.task(broken)
        self.assertIn("restart: failed, skipped or unexecuted", list(records.gaps(
            self.checkpoint, run["revision"], run["snapshot"],
        )))


class Experience(unittest.TestCase):
    def test_unknown_metrics_and_invalid_decisions(self):
        data = records.read(EXPERIENCE)
        records.experience(data)
        for field, value in [("elapsed_seconds", -1), ("decision", "automatic"), ("interventions", False)]:
            with self.assertRaises(ValueError):
                records.experience({**data, field: value})

    def test_selective_recall_preserves_failures_and_successes(self):
        import json
        from unittest.mock import patch

        prior_failure = records.read(EXPERIENCE)
        prior_success = dict(
            prior_failure, outcome="verified", evidence=["7/7 local SQLite cases passed"],
            worked=["Commit row and cursor in one transaction"],
            hypothesis="Atomic writes prevent replay", decision="inconclusive",
        )
        with tempfile.TemporaryDirectory() as temp:
            archive = Path(temp)
            names = ["recovery-20261204-verified.json", "recovery-20261203-interrupted.json"]
            for name, record in zip(names, (prior_success, prior_failure)):
                (archive / name).write_text(json.dumps(record))
            for name in ["recovery-20261205-invalid", "recovery-20261201-old",
                         "recovery-ui-20261206-other", "ui-20261206-other"]:
                (archive / (name + ".json")).write_text("unreadable")
            output, diagnostics = io.StringIO(), io.StringIO()
            with patch.object(records, "read", wraps=records.read) as reader:
                with contextlib.redirect_stdout(output), contextlib.redirect_stderr(diagnostics):
                    records.recall(archive, "recovery")
            self.assertEqual([call.args[0].name for call in reader.call_args_list],
                             ["recovery-20261205-invalid.json", *names])
            self.assertEqual([line.split()[0] for line in output.getvalue().splitlines()], names)
            self.assertIn("Skipped invalid experience", diagnostics.getvalue())
            self.assertIn("Commit row and cursor", records.read(archive / names[0])["worked"][0])
            self.assertIn("4/7", records.read(archive / names[1])["evidence"][0])
            self.assertEqual(records.read(archive / names[0])["decision"], "inconclusive")
            with self.assertRaises(ValueError):
                records.recall(archive, "../*")
