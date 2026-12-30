"""Regrade a trusted fixture candidate and print an updated synthetic checkpoint."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

from evaluation.check import CASES
from tools import records

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "skills/adaptive-execution-controller/references/task.json"
GRADER = ROOT / "evaluation/check.py"
GRADER_HASH = "bf09c02dfd98211f146e43a32e58bce0a2b76b3ed83baeabc974fb36c30f37e8"


def fingerprint(path):
    return sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("--checkpoint", type=Path, default=PLAN)
    args = parser.parse_args()
    plan = records.read(PLAN)
    task = records.read(args.checkpoint)
    records.task(task)
    for key in ("repository", "branch", "revision", "objective", "criteria", "checks", "approvals", "constraints"):
        records.require(task[key] == plan[key], f"unexpected fixture {key}")
    records.require(not task["blockers"], "resolve blockers before grading")
    records.require(fingerprint(GRADER) == GRADER_HASH, "grader changed")
    digest = fingerprint(args.candidate)
    result = subprocess.run(
        [sys.executable, "-I", str(GRADER), args.candidate.resolve()],
        capture_output=True, text=True, timeout=45,
    )
    lines = result.stdout.splitlines()
    records.require(fingerprint(GRADER) == GRADER_HASH and fingerprint(args.candidate) == digest,
                    "grader or candidate changed during evaluation")
    records.require(result.returncode in (0, 1) and len(lines) == len(CASES) + 2
                    and lines[0] == "Candidate SHA-256 " + digest, "invalid grader result")
    failed = [name for name in CASES if f"{name} pass" not in lines]
    records.require(bool(failed) == bool(result.returncode), "contradictory grader result")
    if task["snapshot"] != digest:
        task["attempts"].append(f"Replaced {task['snapshot']}. Previous state: {task['state']}")
    task.update(snapshot=digest, state=lines[-1], outstanding=failed,
                modified_paths=[] if digest == plan["snapshot"] else ["importer.py"],
                next_action="Investigate " + failed[0] if failed else "Report verified fixture results")
    for name in task["checks"]:
        task["evidence"][name] = dict(
            revision=task["revision"], snapshot=digest, level="integration",
            environment="local-sqlite", command="python3 -I evaluation/check.py <candidate>",
            status="fail" if failed else "pass", exit_code=result.returncode,
            executed=len(CASES), failed=len(failed), skipped=0, output=result.stdout.strip(),
        )
    records.task(task)
    print(json.dumps(task, indent=2))
    return result.returncode


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        sys.exit(f"Cannot resume: {error}")
