"""Validate local records. Never run recorded commands or write to records."""
import argparse
import json
import math
from pathlib import Path
import re
import sys

LEVELS = {"static", "build", "unit", "integration", "native", "browser", "deployed", "human"}
CATEGORY = re.compile(r"[a-z][a-z0-9-]*")
EMPTY_RUN = re.compile(
    r"\b(?:no (?:tests?|checks?)|(?:ran |collected )?0 (?:tests?|checks?|passed|items?)|"
    r"[1-9]\d* (?:failed|failures?|skipped|errors?)|(?:failed|failures?|skipped|errors?)[:= ]+[1-9]\d*|"
    r"dry[- ]run|not (?:run|executed)|[1-9]\d* deselected|FAILED \()",
    re.I,
)
PASS_TOTAL = re.compile(r"(?m)^ *(\d+) */ *(\d+) +passed\b", re.I)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "duplicate JSON field")
    return result


def read(path):
    data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    require(isinstance(data, dict), "expected a JSON object")
    return data


def text(value):
    return isinstance(value, str) and bool(value.strip())


def fields(data, strings, lists=""):
    require(isinstance(data, dict), "expected an object")
    for key in strings.split():
        require(text(data.get(key)), f"missing or empty {key}")
    for key in lists.split():
        require(isinstance(data.get(key), list) and all(map(text, data[key])), f"invalid {key}")


def count(value):
    return type(value) is int and value >= 0


def experience(data):
    fields(data, "format category complexity client strategy toolkit outcome rework decision",
           "evidence worked went_wrong failed_approaches discoveries uncertainty")
    require(data["format"] == "lytekit.experience/1", "unknown experience version")
    require(CATEGORY.fullmatch(data["category"]), "invalid category")
    require(data["evidence"] and data["decision"] in ("retain", "revise", "reject", "inconclusive"),
            "expected evidence and review decision")
    for key in ("interventions", "correction_cycles"):
        require(key in data and (data[key] is None or count(data[key])), f"invalid {key}")
    for key in ("model", "effort", "usage", "hypothesis", "experiment", "evaluation"):
        require(key in data and (data[key] is None or text(data[key])), f"invalid {key}")
    if data["decision"] != "inconclusive":
        fields(data, "hypothesis experiment evaluation")
    seconds = data.get("elapsed_seconds", False)
    require(seconds is None or (type(seconds) in (int, float) and seconds >= 0 and math.isfinite(seconds)),
            "invalid elapsed_seconds")


def task(data):
    fields(data, "format objective repository branch revision snapshot state next_action",
           "constraints decisions findings attempts modified_paths outstanding approvals blockers")
    require(data["format"] == "lytekit.task/1", "unknown task version")
    require(data["approvals"], "state the approval boundary")
    for key in ("criteria", "checks", "evidence"):
        require(isinstance(data.get(key), dict) and all(map(text, data[key])), f"invalid {key}")
    require(data["criteria"] and all(map(text, data["criteria"].values())), "missing criteria")
    covered = set()
    for name, check in data["checks"].items():
        fields(check, "criterion level environment signal")
        require(check["level"] in LEVELS, f"{name} invalid level")
        covered.add(check["criterion"])
    require(covered == set(data["criteria"]), "missing check or unknown criterion")
    for name, run in data["evidence"].items():
        require(name in data["checks"], "unexpected evidence")
        fields(run, "status revision snapshot environment level command")
        require(run["status"] in ("pass", "fail", "skipped", "blocked"), "invalid status")
        require(run["level"] in LEVELS and isinstance(run.get("output"), str), "invalid level or output")
        require(all(count(run.get(k)) for k in ("executed", "failed", "skipped")), "invalid counts")
        require("exit_code" in run and (run["exit_code"] is None or type(run["exit_code"]) is int),
                "expected exit_code or null")


def gaps(data, revision, snapshot, plan=None):
    task(data)
    if plan is not None:
        task(plan)
        for key in ("repository", "objective", "criteria", "checks", "approvals", "constraints"):
            if data[key] != plan[key]:
                yield f"changed plan: {key}"
    if data["revision"] != revision or data["snapshot"] != snapshot:
        yield "stale task revision or snapshot"
    if data["blockers"] or data["outstanding"]:
        yield "open blockers or outstanding work"
    for name, check in data["checks"].items():
        run = data["evidence"].get(name)
        if not run:
            yield f"{name}: missing evidence"
            continue
        for key in ("level", "environment", "revision", "snapshot"):
            expected = check[key] if key in ("level", "environment") else data[key]
            if run[key] != expected:
                yield f"{name}: {key} mismatch"
        if run["status"] != "pass" or not run["executed"] or run["failed"] or run["skipped"]:
            yield f"{name}: failed, skipped or unexecuted"
        if run["exit_code"] != 0 and not (run["exit_code"] is None and check["level"] == "human"):
            yield f"{name}: failed command or missing exit status"
        output = run["output"]
        partial = any(int(passed) != int(total) or int(total) == 0
                      for passed, total in PASS_TOTAL.findall(output))
        if check["signal"] not in output.splitlines() or EMPTY_RUN.search(output) or partial:
            yield f"{name}: missing signal or suspect output"


def recall(directory, category):
    require(CATEGORY.fullmatch(category), "invalid category")
    require(directory.is_dir(), "missing archive directory")
    names = sorted(directory.glob(f"{category}-" + "[0-9]" * 8 + "-*.json"), reverse=True)
    for path in names[:3]:
        try:
            require(not path.is_symlink() and path.is_file(), "expected regular archive file")
            record = read(path)
            experience(record)
            require(record["category"] == category, "filename and category disagree")
        except (OSError, ValueError, OverflowError):
            print(f"Skipped invalid experience {path.name}", file=sys.stderr)
            continue
        print(path.name, record["toolkit"], record["outcome"], record["complexity"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="mode", required=True)
    for mode in ("task", "experience", "verify", "recall"):
        command = commands.add_parser(mode)
        command.add_argument("path", type=Path)
        if mode == "verify":
            command.add_argument("--revision", required=True)
            command.add_argument("--snapshot", required=True)
            command.add_argument("--plan", type=Path, help="independent original task record")
        if mode == "recall":
            command.add_argument("category")
    args = parser.parse_args()
    if args.mode == "recall":
        recall(args.path, args.category)
        return 0
    data = read(args.path)
    if args.mode == "verify":
        plan = read(args.plan) if args.plan else None
        errors = list(gaps(data, args.revision, args.snapshot, plan))
        if errors:
            print(*errors, sep="\n")
            return 1
        print("Consistent recorded checks. Review the original evidence.")
    else:
        (task if args.mode == "task" else experience)(data)
        print("Valid record structure")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, OverflowError) as error:
        sys.exit(f"Invalid record: {error}")
