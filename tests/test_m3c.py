"""Exercise boundary evidence using the existing task-record validator."""
from copy import deepcopy
from pathlib import Path
import unittest

from tools import records

EXAMPLE = (Path(__file__).resolve().parents[1]
           / "skills/adaptive-execution-controller/references/task.json")


class BoundaryEvidence(unittest.TestCase):
    def test_build_mock_and_local_passes_cannot_fill_other_boundaries(self):
        plan = records.read(EXAMPLE)
        checks = {
            "build": ("build", "local", "build passed"),
            "mock": ("integration", "local-api-mock", "mock passed"),
            "api": ("integration", "local-real-api-and-store", "api round trip passed"),
            "browser": ("browser", "local-browser", "save and reload passed"),
            "deployed": ("deployed", "authorized-staging", "staging save passed"),
        }
        plan["criteria"] = {name: signal for name, (_, _, signal) in checks.items()}
        plan["checks"] = {
            name: dict(criterion=name, level=level, environment=environment, signal=signal)
            for name, (level, environment, signal) in checks.items()
        }
        plan.update(evidence={}, outstanding=[], blockers=[])
        state = deepcopy(plan)

        def observe(name):
            level, environment, signal = checks[name]
            return dict(revision=plan["revision"], snapshot=plan["snapshot"],
                        status="pass", level=level, environment=environment,
                        command=f"synthetic {name} check", output=signal,
                        exit_code=0, executed=1, failed=0, skipped=0)

        for name in ("build", "mock"):
            state["evidence"][name] = observe(name)
        state["evidence"]["api"] = {**observe("api"), "environment": "local-api-mock"}

        def gaps():
            return list(records.gaps(state, plan["revision"], plan["snapshot"], plan))

        self.assertEqual(gaps(), [
            "api: environment mismatch", "browser: missing evidence", "deployed: missing evidence",
        ])

        state["evidence"]["api"] = observe("api")
        state["evidence"]["browser"] = {
            **observe("browser"), "status": "blocked", "executed": 0,
            "exit_code": None, "output": "browser unavailable",
        }
        self.assertIn("browser: failed, skipped or unexecuted", gaps())
        self.assertIn("deployed: missing evidence", gaps())

        state["evidence"]["browser"] = observe("browser")
        self.assertEqual(gaps(), ["deployed: missing evidence"])
        state["evidence"]["deployed"] = observe("deployed")
        self.assertEqual(gaps(), [])
