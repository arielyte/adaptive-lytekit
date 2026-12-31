from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from tools import inspect_install as audit


class Distribution(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.router = self.root / "adaptive-model-router"

    def copy_packages(self):
        for name, package in audit.PACKAGES.items():
            for file in package["files"]:
                dest = self.root / name / file
                dest.parent.mkdir(exist_ok=True, parents=True)
                dest.write_bytes((audit.ROOT / package["source"] / file).read_bytes())

    def report(self):
        return "\n".join(audit.inspect([self.root]))

    def test_manifest_covers_every_resource(self):
        self.assertEqual(len(audit.PACKAGES), 3)
        for name, package in audit.PACKAGES.items():
            base = audit.ROOT / package["source"]
            files = {"SKILL.md", "agents/openai.yaml", "LICENSE"}
            self.assertEqual((base / "LICENSE").read_bytes(), (audit.ROOT / "LICENSE").read_bytes())
            files.update(str(f.relative_to(base)) for f in (base / "references").rglob("*") if f.is_file())
            self.assertEqual(files, set(package["files"]))
            self.assertEqual(audit.compare(base, package["files"]), [])
            skill = (base / "SKILL.md").read_text()
            self.assertIn("name: " + name, skill)
            self.assertIn(audit.MANIFEST["version"], skill)
            self.assertIn("allow_implicit_invocation: false", (base / "agents/openai.yaml").read_text())
            for file in files:
                if file.endswith(".md"):
                    for link in re.findall(r"\]\((?!https://)([^)]+)\)", (base / file).read_text()):
                        self.assertTrue((base / file).parent.joinpath(link).is_file(), link)

    def test_linked(self):
        for name, package in audit.PACKAGES.items():
            (self.root / name).symlink_to(audit.ROOT / package["source"])
        self.assertEqual(self.report().count("(linked): current"), 3)

    def test_copy_stale_incomplete_and_alias(self):
        self.copy_packages()
        self.assertEqual(self.report().count("(directory/copy): current"), 3)
        (self.router / "references/experience.md").write_text("earlier version")
        (self.router / "agents/openai.yaml").unlink()
        (self.root / "another-name").symlink_to(self.router)
        first = self.report()
        self.assertIn("duplicate entries", first)
        self.assertIn("incomplete agents/openai.yaml", first)
        self.assertIn("stale or modified references/experience.md", first)
        self.assertEqual(first, self.report())
        self.assertTrue((self.root / "another-name").is_symlink())
        self.assertEqual((self.router / "references/experience.md").read_text(), "earlier version")

    def test_missing_broken_and_inaccessible(self):
        self.assertEqual(self.report().count(": missing"), 3)
        self.router.symlink_to(self.root / "absent")
        self.assertIn("broken link", self.report())
        with patch.object(Path, "iterdir", side_effect=PermissionError):
            report = self.report()
            self.assertIn("unknown root", report)
            self.assertNotIn("missing", report)

    def test_duplicate_across_roots(self):
        self.copy_packages()
        second = self.root / "other"
        second.mkdir()
        (second / self.router.name).symlink_to(self.router)
        self.assertIn("adaptive-model-router: duplicate entries", audit.inspect([self.root, second]))

    def test_standalone_distribution_uses_only_manifest_files(self):
        release = self.root / "release"
        audit.stage(release)
        with self.assertRaises(FileExistsError):
            audit.stage(release)
        for name, package in audit.PACKAGES.items():
            folder = release / name
            self.assertEqual({p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file()},
                             set(package["files"]))
            self.assertFalse(any(p.is_symlink() for p in folder.rglob("*")))
            for item in folder.rglob("*.md"):
                for link in re.findall(r"\]\((?!https://)([^)]+)\)", item.read_text()):
                    self.assertTrue((item.parent / link).resolve().is_relative_to(folder))
                    self.assertTrue((item.parent / link).is_file())

        portable = self.root / "utilities"
        (portable / "tools").mkdir(parents=True)
        shutil.copyfile(audit.ROOT / "lytekit.json", portable / "lytekit.json")
        for name in ("inspect_install.py", "records.py"):
            shutil.copyfile(audit.ROOT / "tools" / name, portable / "tools" / name)

        def run(tool, *args):
            return subprocess.run(
                [sys.executable, "-I", portable / "tools" / tool, *args],
                cwd=portable, check=True, capture_output=True, text=True, timeout=10,
            )

        result = run("inspect_install.py", release)
        self.assertEqual(result.stdout.count("(directory/copy): current"), 3)
        checkpoint = release / "adaptive-execution-controller/references/task.json"
        experience = release / "adaptive-model-router/references/recovery-example.json"
        self.assertIn("Valid record", run("records.py", "task", checkpoint).stdout)
        self.assertIn("Valid record", run("records.py", "experience", experience).stdout)
