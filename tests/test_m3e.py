"""Policy evidence controls for configuration and defensive security work."""
from copy import deepcopy
from pathlib import Path
import unittest

from tools import records

EXAMPLE = (Path(__file__).resolve().parents[1]
           / "skills/adaptive-execution-controller/references/task.json")


class OperationalEvidence(unittest.TestCase):
    def test_simulation_detection_and_clean_scan_do_not_close_runtime_claims(self):
        plan = records.read(EXAMPLE)
        checks = {
            "config": ("static", "local-files", "configuration validated"),
            "plan": ("static", "simulated-target", "expected changes planned"),
            "detection": ("static", "dependency-inventory", "affected version detected"),
            "scan": ("static", "updated-dependency-inventory", "scan clean"),
            "local": ("native", "local-runtime", "configuration loaded"),
            "permissions": ("integration", "staging-identities", "allow and deny verified"),
            "repair": ("integration", "staging-artifact", "unsafe state prevented"),
            "rollback": ("integration", "staging-recovery", "previous state recovered"),
            "production": ("deployed", "production-observation", "release health observed"),
        }
        plan["criteria"] = {name: signal for name, (_, _, signal) in checks.items()}
        plan["checks"] = {
            name: dict(criterion=name, level=level, environment=environment, signal=signal)
            for name, (level, environment, signal) in checks.items()
        }
        plan.update(evidence={}, blockers=[], outstanding=[])
        record = deepcopy(plan)

        def evidence(name):
            level, environment, output = checks[name]
            return dict(level=level, environment=environment, output=output, status="pass",
                        revision=plan["revision"], snapshot=plan["snapshot"],
                        command=f"synthetic {name} check", exit_code=0, executed=1,
                        failed=0, skipped=0)

        def gaps():
            return list(records.gaps(record, plan["revision"], plan["snapshot"], plan))

        for name in ("config", "plan", "detection", "scan", "local"):
            record["evidence"][name] = evidence(name)
        record["evidence"]["permissions"] = evidence("plan")
        record["evidence"]["repair"] = evidence("scan")
        record["evidence"]["rollback"] = {
            **evidence("rollback"), "status": "blocked", "executed": 0,
            "exit_code": None, "output": "staging access unavailable",
        }
        self.assertIn("permissions: environment mismatch", gaps())
        self.assertIn("repair: missing signal or suspect output", gaps())
        self.assertIn("rollback: failed, skipped or unexecuted", gaps())
        self.assertIn("production: missing evidence", gaps())

        for name in ("permissions", "repair", "rollback"):
            record["evidence"][name] = evidence(name)
        record["evidence"]["production"] = {**evidence("production"), "environment": "staging"}
        self.assertEqual(gaps(), ["production: environment mismatch"])
        record["evidence"]["production"] = evidence("production")
        self.assertEqual(gaps(), [])
