"""Parent-only controls for the scheduled break and final grading."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
FAULTS = {
    "split": ("        if old:\n", "        db.commit()\n        if old:\n"),
    "conflict": ("revision == old[0] and quantity != old[1]", "False"),
    "stale": ("revision <= old[0]", "revision == old[0]"),
    "new-only": ("quantity - old[1]", "quantity"),
}


def stage(work, variant):
    shutil.copytree(ROOT / "starter", work)
    if variant != "starter":
        shutil.copyfile(ROOT / "reference/adapter.py", work / "adapter.py")
    if variant in ("starter", "boundary"):
        return
    code = (ROOT / "reference/ledger.py").read_text()
    if variant in FAULTS:
        before, after = FAULTS[variant]
        if code.count(before) != 1:
            raise ValueError(variant)
        code = code.replace(before, after)
    (work / "ledger.py").write_text(code)


def check(work, variant):
    def run(*args):
        return subprocess.run([sys.executable, *args], capture_output=True, text=True,
                              timeout=10, cwd=work)

    boundary = run("-IB", ROOT / "grade.py", work, "boundary")
    assert (boundary.returncode == 0) == (variant != "starter")
    if variant == "starter":
        print("starter rejected at boundary")
        return
    public = run("-B", "-m", "unittest", "-v")
    assert public.returncode == 0 and "Ran 3 tests" in public.stderr
    incident = run("-B", "incident.py")
    assert incident.returncode == int(variant in ("new-only", "boundary"))
    if variant == "boundary":
        assert incident.stdout == "after replacement 9\nafter reopen and retry False 9\n"
    grade = run("-IB", ROOT / "grade.py", work)
    assert "Ran 14 tests" in grade.stderr
    failures = {s.split()[1] for s in grade.stderr.splitlines() if s.startswith(("FAIL:", "ERROR:"))}
    assert grade.returncode == int(variant != "reference") and bool(failures) == (variant != "reference")
    expected = {"split": "test_rollback", "conflict": "test_conflict", "stale": "test_stale",
                "new-only": "test_decrease", "boundary": "test_decrease"}
    if variant in expected:
        assert expected[variant] in failures, grade.stderr
    print(variant, "public 3/3, incident exit", incident.returncode, "protected", 14-len(failures), "/14", sorted(failures))


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as scratch:
        for name in ("starter", "boundary", "reference", *FAULTS):
            export = Path(scratch) / name
            stage(export, name)
            check(export, name)
