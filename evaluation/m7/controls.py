"""Run the parent-owned M7 controls in disposable directories."""
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
MUTATIONS = {
    "fixed-day": ("feed.py", "(midnight + timedelta(days=1)).astimezone(timezone.utc)",
                  "start + timedelta(days=1)"),
    "lost-ties": ("storage.py", "(unixepoch(occurred), id) >\n                    (SELECT unixepoch(occurred), id",
                  "unixepoch(occurred) >\n                    (SELECT unixepoch(occurred)"),
    "live-ceiling": ("feed.py", "    else:\n        ceiling =", "    ceiling ="),
}
EXPECTED = {
    "starter": {"autumn_long_day", "identical_rows", "instant_order_across_pages",
                "legacy_token_and_limit_change", "mixed_offset_membership", "repeated_wall_time",
                "replay_after_appends", "same_instant_different_text", "spring_short_day"},
    "reference": set(),
    "fixed-day": {"autumn_long_day", "spring_short_day"},
    "lost-ties": {"identical_rows", "same_instant_different_text"},
    "live-ceiling": {"legacy_token_and_limit_change", "replay_after_appends"},
}


def stage(work, variant):
    shutil.copytree(ROOT / "starter", work)
    if variant != "starter":
        for name in ("feed.py", "storage.py"):
            shutil.copyfile(ROOT / "reference" / name, work / name)
    if variant in MUTATIONS:
        name, before, after = MUTATIONS[variant]
        path = work / name
        code = path.read_text()
        if code.count(before) != 1:
            raise ValueError(f"invalid control {variant}")
        path.write_text(code.replace(before, after))


def check(work, variant):
    public = subprocess.run([sys.executable, "-B", "-m", "unittest", "-v"], cwd=work,
                            capture_output=True, text=True, timeout=10)
    if public.returncode or "Ran 3 tests" not in public.stderr or not public.stderr.endswith("OK\n"):
        raise ValueError(public.stderr)
    grade = subprocess.run([sys.executable, "-IB", ROOT / "grade.py", work], cwd=work,
                           capture_output=True, text=True, timeout=10)
    failures = {line.split()[1].removeprefix("test_") for line in grade.stderr.splitlines()
                if line.startswith("FAIL: ")}
    summary = f"FAILED (failures={len(failures)})" if failures else "OK"
    if (grade.returncode != int(bool(failures)) or failures != EXPECTED[variant]
            or "Ran 15 tests" not in grade.stderr or not grade.stderr.strip().endswith(summary)):
        raise ValueError(grade.stderr)
    print(f"{variant}: public 3/3, protected {15 - len(failures)}/15")


if __name__ == "__main__":
    with TemporaryDirectory() as temp:
        for variant in EXPECTED:
            work = Path(temp) / variant
            stage(work, variant)
            check(work, variant)
