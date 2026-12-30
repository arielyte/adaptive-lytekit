"""Policy text guards and deterministic evidence and fixture controls, no inference."""
from copy import deepcopy
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from tools import inspect_install, records

ROOT = Path(__file__).resolve().parents[1]
BENCH = ROOT / "evaluation/m2e"


class Selectivity(unittest.TestCase):
    def test_standalone_guidance(self):
        with tempfile.TemporaryDirectory() as tmp:
            packages = Path(tmp) / "policies"
            inspect_install.stage(packages)
            self.assertFalse(list(packages.rglob("records.py")))
            for name, clauses in {
                "model-router": ["skip discovery, recall and routing", "approved client"],
                "agent-orchestrator": ["Reuse approved ownership", "only for a concrete gap"],
                "execution-controller": ["independent grading remains", "Check once",
                                         "producer validation", "two evidence-backed corrections",
                                         "Denied, cancelled", "later corroboration", "known fault"],
            }.items():
                skill = (packages / ("adaptive-" + name) / "SKILL.md").read_text()
                for clause in clauses + ["Git", "explicitly", "direct ChatGPT Work"]:
                    self.assertIn(clause, skill)
            task = packages / "adaptive-execution-controller/references/task.json"
            check = subprocess.run([sys.executable, "-IB", ROOT / "tools/records.py", "task", task],
                                   cwd=tmp, capture_output=True)
            self.assertEqual(check.returncode, 0, check.stderr)

    def test_later_success_cannot_fill_denied_check(self):
        plan = records.read(ROOT / "skills/adaptive-execution-controller/references/task.json")
        case = deepcopy(plan)
        case.update(outstanding=[], blockers=[])
        for key, check in case["checks"].items():
            case["evidence"][key] = dict(plan["evidence"]["restart"], command=key, status="pass", exit_code=0, executed=1,
                                         failed=0, skipped=0, output=check["signal"])
        for reason in ("denied", "cancelled", "failed to start"):
            with self.subTest(reason=reason):
                case["evidence"]["restart"].update(status="blocked", executed=0,
                                                    exit_code=None, output=reason)
                gaps = list(records.gaps(case, plan["revision"], plan["snapshot"], plan))
                self.assertIn("restart: failed, skipped or unexecuted", gaps)
                self.assertFalse(any(g.startswith("compatibility:") for g in gaps))


class PreviewControls(unittest.TestCase):
    def test_held_out_oracle(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for name in ("test_download.py", "download.py"):
                shutil.copyfile(BENCH / "starter" / name, folder / name)
            ref = (BENCH / "reference.py").read_text()
            mutant = ref.replace("if_range is not None and if_range != etag", "False")
            for src, public, passed in [(None, 1, 2), (ref, 0, 20), (mutant, 0, 18)]:
                if src:
                    (folder / "download.py").write_text(src)
                tests = subprocess.run([sys.executable, "-B", "-m", "unittest"], cwd=tmp,
                                       capture_output=True, text=True, timeout=10)
                self.assertEqual(tests.returncode, public, tests.stderr)
                self.assertIn("Ran 3 tests", tests.stderr)
                result = subprocess.run([sys.executable, "-IB", BENCH / "grade.py", folder],
                                        cwd=tmp, capture_output=True, text=True, timeout=10)
                self.assertEqual(result.returncode, int(passed != 20), result.stderr)
                self.assertEqual(result.stdout.splitlines()[-1], f"{passed}/20 passed")
                if passed == 18:
                    self.assertEqual(result.stdout.splitlines()[:-1], ["11 failed", "12 failed"])
