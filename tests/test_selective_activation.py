"""Static checks on published instructions and examples, independent of model behavior."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
ROUTER = (ROOT / "SKILL.md").read_text()
CONTROLLER = (ROOT / "skills/adaptive-execution-controller/SKILL.md").read_text()
ORCHESTRATOR = (ROOT / "skills/adaptive-agent-orchestrator/SKILL.md").read_text()
SKILLS = (ROUTER, CONTROLLER, ORCHESTRATOR)


class SelectiveActivation(unittest.TestCase):
    def test_approved_decisions(self):
        self.assertIn("For fixed assignments, skip discovery, recall and routing", ROUTER)
        for skill in SKILLS:
            self.assertIn("Reuse approved settings, strategy and checks", skill)

    def test_planning_produces_standalone_prompt(self):
        examples = (ROOT / "README.md").read_text().split("### Explicit invocation")[1]
        request, prompt = re.findall(r"```text\n(.*?)```", examples, re.S)
        self.assertIn("$adaptive-execution-controller", request)
        self.assertNotIn("$adaptive-", prompt)
        for requirement in ("importer.py", "Verify restart", "Stop on", "Do not publish"):
            self.assertIn(requirement, prompt)

    def test_routine_implementation(self):
        self.assertIn("native navigation and tests for routine work", ORCHESTRATOR)
        for skill in SKILLS:
            self.assertIn("without automatic skill invocations", skill)

    def test_consequential_work(self):
        self.assertIn("Protect the acceptance matrix", CONTROLLER)
        self.assertIn("known fault", CONTROLLER)
        self.assertIn("Never weaken tests", CONTROLLER)

    def test_independent_explicit_use(self):
        for skill in SKILLS:
            self.assertIn("Use independently", skill)
            self.assertIn("on explicit request", skill)
            self.assertIn("ordinary chat and direct ChatGPT Work", skill)
            self.assertIn("Never invoke skills recursively", skill)

    def test_one_progress_view(self):
        for skill in SKILLS:
            self.assertIn("one Progress View", skill)
            self.assertIn("reuse host progress", skill.lower())
            self.assertIn("quiet requests", skill)
