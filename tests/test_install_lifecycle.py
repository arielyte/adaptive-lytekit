from hashlib import sha256
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

from tools import install_lytekit as installer


audit = installer.audit
ROUTER = "adaptive-model-router"


@unittest.skipUnless(os.name == "posix", "installer mutations require POSIX")
class InstallLifecycle(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.work = Path(temp.name).resolve()
        self.root = self.work / "client" / "skills"
        self.state = self.root.with_name(".lytekit-skills")
        self.live = self.root / ROUTER
        self.tool = audit.ROOT / "tools/install_lytekit.py"

    def run_tool(self, action, *args, ok=True, tool=None, client="codex"):
        target = [] if action == "export" else [client, "--root", self.root]
        result = subprocess.run(
            [sys.executable, "-IB", tool or self.tool, action, *target, *args],
            capture_output=True, text=True, timeout=10,
        )
        self.assertEqual(result.returncode, 0 if ok else 1, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def snapshot(self):
        return {
            path.relative_to(self.work): (path.lstat().st_mode, path.lstat().st_ino,
                os.readlink(path) if path.is_symlink() else path.read_bytes() if path.is_file() else None)
            for path in self.work.rglob("*")
        }

    def install_one(self):
        return self.run_tool("install", "--skill", ROUTER, "--apply")

    def test_read_only_then_clean_shared_install(self):
        self.assertIn("missing", self.run_tool("status", ok=False))
        self.assertIn("Dry run", self.run_tool("install"))
        self.assertEqual(self.snapshot(), {})
        self.run_tool("install", "--apply")
        after = self.snapshot()
        self.assertEqual(self.run_tool("status").count("current"), 3)
        self.assertEqual(self.run_tool("status", client="antigravity").count("current"), 3)
        self.assertIn("No changes needed", self.run_tool("install", "--apply"))
        self.run_tool("uninstall")
        self.assertEqual(self.snapshot(), after)
        self.assertTrue(all(installer.managed(self.root / name, self.root, name)
                            for name in audit.PACKAGES))

    def portable_distribution(self, version):
        distribution = self.work / "distribution"
        distribution.mkdir()
        audit.stage(distribution / "skills")
        (distribution / "tools").mkdir()
        for source in ("install_lytekit.py", "inspect_install.py"):
            shutil.copyfile(self.tool.with_name(source), distribution / "tools" / source)
        manifest = json.loads(json.dumps(audit.MANIFEST))
        manifest["version"] = version
        for name, package in manifest["packages"].items():
            package["source"] = f"skills/{name}"
            path = distribution / package["source"] / "SKILL.md"
            path.write_text(path.read_text().replace(audit.MANIFEST["version"], version))
            package["files"]["SKILL.md"] = sha256(path.read_bytes()).hexdigest()
        (distribution / "lytekit.json").write_text(json.dumps(manifest))
        return distribution, manifest

    def test_upgrade_and_rollback_with_portable_older_distribution(self):
        previous, manifest = self.portable_distribution("1.0.0-fixture")
        self.run_tool("install", "--skill", ROUTER, "--apply", tool=previous / "tools" / self.tool.name)
        self.assertIn("managed 1.0.0-fixture, different release",
                      self.run_tool("status", "--skill", ROUTER, ok=False))
        self.assertIn("use update", self.run_tool("install", "--skill", ROUTER, "--apply", ok=False))
        self.run_tool("update", "--skill", ROUTER)
        outcome = self.run_tool("update", "--skill", ROUTER, "--apply")
        transaction = re.search(r"saved-[a-f0-9]{32}", outcome).group()
        self.assertFalse((self.state / transaction).is_relative_to(self.root))
        self.assertIn("current", self.run_tool("status", "--skill", ROUTER))
        after = self.snapshot()
        self.run_tool("rollback", transaction)
        self.assertEqual(self.snapshot(), after)
        self.run_tool("rollback", transaction, "--apply")
        self.assertIn(manifest["version"], (self.live / "SKILL.md").read_text())
        self.assertEqual(installer.managed(self.live, self.root, ROUTER)["files"],
                         manifest["packages"][ROUTER]["files"])

    def test_unmanaged_alias_duplicate_and_broken_link_are_preserved(self):
        self.root.mkdir(parents=True)
        self.live.symlink_to(self.work / "missing")
        self.assertIn("broken link", self.run_tool("status", ok=False))
        self.run_tool("install", "--apply", ok=False)
        self.assertTrue(self.live.is_symlink())
        self.live.unlink()
        audit.stage_package(self.live, ROUTER)
        self.assertIn("unmanaged", self.run_tool("install", "--apply", ok=False))
        self.live.rename(self.root / "friendly-name")
        self.assertIn("alias of", self.run_tool("status", ok=False))
        self.run_tool("install", "--apply", ok=False)
        self.assertFalse(self.live.exists())
        self.assertFalse(self.state.exists())
        (self.root / "friendly-name").rename(self.live)
        extra = self.work / "second"
        extra.mkdir()
        (extra / ROUTER).symlink_to(self.live)
        before = self.snapshot()
        self.assertIn("duplicate entries", self.run_tool("status", "--also-root", extra, ok=False))
        self.run_tool("uninstall", "--also-root", extra, "--apply", ok=False)
        self.assertEqual(self.snapshot(), before)

    def test_local_modifications_and_missing_resources_block_mutation(self):
        self.install_one()
        skill = self.live / "SKILL.md"
        skill.write_bytes(skill.read_bytes() + b"\nlocal changes\n")
        before = self.snapshot()
        self.assertIn("modified package bytes", self.run_tool("uninstall", "--skill", ROUTER, "--apply", ok=False))
        self.assertEqual(self.snapshot(), before)
        skill.unlink()
        self.assertIn("incomplete package layout",
                      self.run_tool("update", "--skill", ROUTER, "--apply", ok=False))
        original = audit.ROOT / audit.PACKAGES[ROUTER]["source"] / "SKILL.md"
        skill.symlink_to(original)
        self.assertIn("modified file type",
                      self.run_tool("uninstall", "--skill", ROUTER, "--apply", ok=False))
        self.assertTrue(skill.is_symlink())

    def test_alias_even_under_another_reserved_name(self):
        self.root.mkdir(parents=True)
        audit.stage_package(self.root / "adaptive-agent-orchestrator", ROUTER)
        self.assertIn("alias of adaptive-model-router", self.run_tool("status", "--skill", ROUTER, ok=False))
        self.run_tool("install", "--skill", ROUTER, "--apply", ok=False)
        self.assertFalse(self.live.exists())
        self.assertFalse(self.state.exists())

    def test_uninstall_only_managed_packages_and_preserve_private_neighbors(self):
        self.install_one()
        neighboring = [self.root / "unrelated/SKILL.md", self.root.parent / "settings.json",
                       self.work / "private/task.json"]
        for path in neighboring:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("synthetic user data")
        self.run_tool("uninstall", "--skill", ROUTER, "--apply")
        self.assertFalse(self.live.exists())
        self.assertTrue(all(path.read_text() == "synthetic user data" for path in neighboring))
        self.assertIn("No changes needed", self.run_tool("uninstall", "--skill", ROUTER, "--apply"))

    def test_ordinary_failure_restores_every_package(self):
        self.run_tool("install", "--apply")
        expected = installer.plan("uninstall", self.root, [self.root], list(audit.PACKAGES))
        installed = {name: (self.root / name).stat().st_ino for name in expected}
        real_move = installer.move

        def fail_second(source, dest):
            if source == self.root / "adaptive-agent-orchestrator":
                raise OSError("synthetic second package failure")
            real_move(source, dest)

        with installer.locked(self.root, self.state, create=False):
            with patch.object(installer, "move", side_effect=fail_second):
                with self.assertRaisesRegex(OSError, "second package failure"):
                    installer.apply(self.root, self.state, expected)
        self.assertFalse((self.state / "pending").exists())
        self.assertEqual({name: (self.root / name).stat().st_ino for name in expected}, installed)
        self.run_tool("status")

    def test_abrupt_stop_recovers_after_old_package_moved(self):
        self.install_one()
        before = installer.managed(self.live, self.root, ROUTER)
        after = dict(before, version="1.0.0-fixture")
        original = self.live.stat().st_ino
        real_move = installer.move

        class Interrupted(BaseException):
            pass

        def stop_between_renames(source, dest):
            if dest == self.live:
                raise Interrupted
            real_move(source, dest)

        with installer.locked(self.root, self.state, create=False):
            with patch.object(installer, "move", side_effect=stop_between_renames):
                with self.assertRaises(Interrupted):
                    installer.apply(self.root, self.state, {ROUTER: dict(before=before, after=after)})
        self.assertFalse(self.live.exists())
        self.assertIn("run recover first", self.run_tool("install", "--apply", ok=False))
        interrupted = self.snapshot()
        self.run_tool("recover")
        self.assertEqual(self.snapshot(), interrupted)
        self.run_tool("recover", "--apply")
        self.assertEqual(self.live.stat().st_ino, original)
        self.assertIn("current", self.run_tool("status", "--skill", ROUTER))

    def test_recovery_refuses_when_live_content_no_longer_matches(self):
        result = self.install_one()
        transaction = re.search(r"saved-[a-f0-9]{32}", result).group()
        (self.live / "user.txt").write_text("synthetic user changes")
        before = self.snapshot()
        self.run_tool("rollback", transaction, "--apply", ok=False)
        self.assertEqual(self.snapshot(), before)

    def test_unsafe_and_invalid_manifests_and_destinations(self):
        manifest = json.loads(json.dumps(audit.MANIFEST))
        path = self.work / "manifest.json"
        for unsafe in ("../escape", "/absolute", "agents/../../escape", "agents\\escape", "agents//file"):
            with self.subTest(path=unsafe):
                manifest["packages"][ROUTER]["files"][unsafe] = "0" * 64
                path.write_text(json.dumps(manifest))
                with self.assertRaisesRegex(ValueError, "unsafe manifest path"):
                    audit.load_manifest(path)
                del manifest["packages"][ROUTER]["files"][unsafe]
        for name, digest in (("skill.md", "0" * 64), ("SKILL.md/file", "0" * 64), ("valid.md", "bad")):
            manifest["packages"][ROUTER]["files"][name] = digest
            path.write_text(json.dumps(manifest))
            with self.assertRaises(ValueError):
                audit.load_manifest(path)
            del manifest["packages"][ROUTER]["files"][name]
        path.write_text('{"product":"Adaptive Lytekit","product":"override"}')
        with self.assertRaisesRegex(ValueError, "duplicate"):
            audit.load_manifest(path)
        self.root.parent.mkdir()
        self.root.symlink_to(self.work)
        self.assertIn("symlink in destination",
                      self.run_tool("install", "--apply", ok=False))
        self.run_tool("export", self.work / "sub/../escape", "--apply", ok=False)
        self.assertFalse(self.state.exists())
        self.assertFalse((self.work / "escape").exists())

    def test_corrupt_or_linked_source_blocks_plan_and_apply_before_writes(self):
        distribution, _ = self.portable_distribution(audit.MANIFEST["version"])
        tool = distribution / "tools" / self.tool.name
        source = distribution / "skills" / ROUTER / "SKILL.md"
        source.write_bytes(source.read_bytes() + b"unexpected")
        before = self.snapshot()
        self.assertIn("stale or modified", self.run_tool("install", tool=tool, ok=False))
        self.run_tool("install", "--apply", tool=tool, ok=False)
        self.assertEqual(self.snapshot(), before)
        source.unlink()
        source.symlink_to(audit.ROOT / "SKILL.md")
        before = self.snapshot()
        self.assertIn("symlink in package source",
                      self.run_tool("export", self.work / "uploads", "--apply", tool=tool, ok=False))
        self.assertEqual(self.snapshot(), before)

    def test_exports_include_exact_standalone_resources_and_exclude_receipts(self):
        packages = self.work / "packages"
        uploads = self.work / "uploads"
        self.run_tool("export", packages)
        self.assertFalse(packages.exists())
        self.run_tool("export", packages, "--apply")
        self.run_tool("export", uploads, "--zip", "--apply")
        for name, package in audit.PACKAGES.items():
            expected = package["files"]
            self.assertEqual(audit.compare(packages / name, expected), [])
            self.assertFalse((packages / name / installer.RECEIPT).exists())
            with ZipFile(uploads / f"{name}.zip") as archive:
                self.assertEqual(set(archive.namelist()), {f"{name}/{file}" for file in expected})
                for file, digest in expected.items():
                    self.assertEqual(sha256(archive.read(f"{name}/{file}")).hexdigest(), digest)
        before = self.snapshot()
        self.run_tool("export", packages, "--apply", ok=False)
        self.assertEqual(self.snapshot(), before)
