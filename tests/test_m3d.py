"""Check that existing task evidence keeps visual acceptance criteria separate."""
from copy import deepcopy
from pathlib import Path
import unittest

from tools import records

EXAMPLE = (Path(__file__).resolve().parents[1]
           / "skills/adaptive-execution-controller/references/task.json")


class VisualEvidence(unittest.TestCase):
    def test_capture_and_scan_leave_observation_and_review_open(self):
        plan = records.read(EXAMPLE)
        checks = {
            "build": ("build", "local", "build passed"),
            "capture": ("browser", "local-narrow", "screenshot saved"),
            "layout": ("browser", "local-narrow", "layout inspected and accepted"),
            "interaction": ("browser", "local-narrow", "save control produces success state"),
            "scan": ("browser", "local-narrow", "automated accessibility scan passed"),
            "keyboard": ("browser", "local-narrow", "keyboard and visible focus observed"),
            "review": ("human", "user-review", "authorized reviewer accepted visual hierarchy"),
        }
        plan["criteria"] = {name: signal for name, (_, _, signal) in checks.items()}
        plan["checks"] = {
            name: dict(criterion=name, level=level, environment=environment, signal=signal)
            for name, (level, environment, signal) in checks.items()
        }
        plan.update(evidence={}, blockers=[], outstanding=[])
        result = deepcopy(plan)

        def observed(name):
            level, environment, output = checks[name]
            return dict(level=level, environment=environment, output=output,
                        status="pass", revision=plan["revision"], snapshot=plan["snapshot"],
                        command=f"synthetic {name} observation", exit_code=0,
                        executed=1, failed=0, skipped=0)

        def gaps():
            return list(records.gaps(result, plan["revision"], plan["snapshot"], plan))

        for name in ("build", "capture", "scan"):
            result["evidence"][name] = observed(name)
        result["evidence"]["layout"] = observed("capture")
        self.assertEqual(gaps(), [
            "layout: missing signal or suspect output", "interaction: missing evidence",
            "keyboard: missing evidence", "review: missing evidence",
        ])

        result["evidence"]["interaction"] = {
            **observed("interaction"), "status": "blocked", "executed": 0,
            "exit_code": None, "output": "browser tool unavailable",
        }
        self.assertIn("interaction: failed, skipped or unexecuted", gaps())

        for name in ("layout", "interaction", "keyboard"):
            result["evidence"][name] = observed(name)
        self.assertEqual(gaps(), ["review: missing evidence"])
        result["evidence"]["review"] = {**observed("review"), "exit_code": None}
        self.assertEqual(gaps(), [])
