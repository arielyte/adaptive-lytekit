"""Static regression checks for the documented continuity decision rules."""
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
CONTROLLER = ROOT / "skills/adaptive-execution-controller"


class ContinuityScenarios(unittest.TestCase):
    def setUp(self):
        skill = (CONTROLLER / "SKILL.md").read_text()
        self.native = skill.split("- **Native resume.**", 1)[1].splitlines()[0]
        self.portable = skill.split("- **Portable checkpoint.**", 1)[1].splitlines()[0]
        self.guide = (CONTROLLER / "references/evidence.md").read_text()

    def test_interrupted_with_reliable_history_and_workspace(self):
        self.assertIn("history, workspace and necessary context remain reliably available",
                      self.native)
        self.assertIn("Skip portable checkpoints, templates and validator discovery", self.native)
        self.assertIn("note only if", self.native)

    def assert_portable_handoff(self, condition):
        self.assertIn(condition, self.portable)
        self.assertIn("source fingerprint", self.portable)
        self.assertIn("Require producer validation before handoff", self.portable)
        self.assertIn("at most two evidence-backed corrections", self.portable)
        self.assertIn("keep the draft private and unvalidated", self.portable)
        self.assertIn("independently obtained current revision and snapshot", self.guide)

    def test_unavailable_history_in_same_client(self):
        self.assert_portable_handoff("unavailable history")

    def test_cross_provider_transfer(self):
        self.assert_portable_handoff("cross-provider transfer")
        self.assertIn("Share only with approval", self.guide)

    def test_explicit_portability_with_history_available(self):
        self.assert_portable_handoff("an explicit portability request")
