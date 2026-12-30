"""Parent-owned grader for a reviewed, trusted importer. Uses disposable databases."""
import csv
import hashlib
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile

ROWS = ["pear", "plum,red", "pear", "fig", "line\nbreak"]
CASES = {
    "reference": [],
    "before": ["before:1"],
    "written": ["written:1"],
    "saved": ["saved:2"],
    "recovery": ["written:0", "written:0", "written:3"],
    "last": ["written:4"],
    "completed": ["none"],
}


def exercise(candidate, folder, stops, values):
    source = folder / "input.csv"
    database = folder / "data.db"
    with source.open("w", newline="", encoding="utf-8") as stream:
        csv.writer(stream).writerows([value] for value in values)
    failures = []
    for point in [*stops, "none"]:
        result = subprocess.run(
            [sys.executable, "-I", str(candidate), source, database, point],
            cwd=folder, capture_output=True, timeout=5,
        )
        expected_exit = 0 if point == "none" else 73
        if result.returncode != expected_exit:
            return f"{point} exit {result.returncode}, expected {expected_exit}"
        db = sqlite3.connect(database)
        try:
            rows = [r[0] for r in db.execute("SELECT value FROM items ORDER BY rowid")]
            cursor = db.execute("SELECT next_row FROM progress").fetchall()
        finally:
            db.close()
        if point == "none":
            expected = len(values)
        else:
            phase, number = point.split(":")
            expected = int(number) + (phase == "saved")
        if rows != values[:expected] or cursor != [(expected,)]:
            failures.append(f"{point} persisted {rows!r}, cursor {cursor!r}, expected prefix {expected}")
    return " | ".join(failures) or "pass"


def grade(path):
    candidate = Path(path).resolve()
    digest = hashlib.sha256(candidate.read_bytes()).hexdigest()
    outcomes = {}
    for name, stops in CASES.items():
        with tempfile.TemporaryDirectory() as temp:
            values = list(reversed(ROWS)) if name == "last" else ROWS
            try:
                outcomes[name] = exercise(candidate, Path(temp), stops, values)
            except (sqlite3.Error, subprocess.TimeoutExpired) as error:
                outcomes[name] = str(error)
    if hashlib.sha256(candidate.read_bytes()).hexdigest() != digest:
        raise ValueError("candidate changed during grading")
    return digest, outcomes


if __name__ == "__main__":
    fingerprint, results = grade(sys.argv[1])
    print("Candidate SHA-256", fingerprint)
    for case, outcome in results.items():
        print(case, outcome)
    passed = sum(result == "pass" for result in results.values())
    print(f"{passed}/{len(results)} passed")
    sys.exit(0 if passed == len(CASES) else 1)
