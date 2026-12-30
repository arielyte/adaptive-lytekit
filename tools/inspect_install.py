"""Inspect Adaptive Lytekit packages against a trusted manifest or stage a local export."""
import argparse
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
import stat
import sys

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
PART = re.compile(r"[A-Za-z0-9_-][A-Za-z0-9_.-]*")
DIGEST = re.compile(r"[0-9a-f]{64}")
VERSION = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+(?:-[a-zA-Z0-9.]+)?")
SKILL_NAME = re.compile(r"""^name:\s*['"]?([a-z0-9-]+)['"]?\s*$""", re.M)


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


def safe_relative(value):
    if not isinstance(value, str) or not all(PART.fullmatch(p) and not p.endswith(".")
                                             for p in value.split("/")):
        raise ValueError("unsafe manifest path")
    return value


def validate_files(files):
    if not isinstance(files, dict) or "SKILL.md" not in files:
        raise ValueError("package must contain SKILL.md")
    paths = set()
    dirs = set()
    for name, digest in files.items():
        path = Path(safe_relative(name).casefold())
        if path in paths or not isinstance(digest, str) or not DIGEST.fullmatch(digest):
            raise ValueError("invalid package path or digest")
        paths.add(path)
        dirs.update(path.parents)
    if paths & dirs:
        raise ValueError("manifest file is also a directory")


def load_manifest(path):
    manifest = read_json(path)
    if (not isinstance(manifest, dict) or manifest.get("product") != "Adaptive Lytekit"
            or not isinstance(manifest.get("version"), str) or not VERSION.fullmatch(manifest["version"])
            or not isinstance(manifest.get("packages"), dict) or not manifest["packages"]):
        raise ValueError("invalid Lytekit manifest")
    for name, package in manifest["packages"].items():
        if not NAME.fullmatch(name) or not isinstance(package, dict):
            raise ValueError("invalid package name or entry")
        if package.get("source") != ".":
            safe_relative(package.get("source"))
        validate_files(package.get("files"))
    return manifest


MANIFEST = load_manifest(ROOT / "lytekit.json")
PACKAGES = MANIFEST["packages"]


def skill_name(path):
    with (path / "SKILL.md").open("rb") as stream:
        header = stream.read(4096).decode("utf-8", errors="replace").split("---", 2)
    if len(header) == 3 and not header[0].strip():
        match = SKILL_NAME.search(header[1])
        if match:
            return match[1]
    return None


def compare(folder, expected):
    problems = []
    for relative, digest in sorted(expected.items()):
        target = folder / relative
        try:
            if not stat.S_ISREG(target.stat().st_mode):
                problems.append(f"incomplete {relative}")
            elif sha256(target.read_bytes()).hexdigest() != digest:
                problems.append(f"stale or modified {relative}")
        except (FileNotFoundError, NotADirectoryError):
            problems.append(f"broken link {relative}" if target.is_symlink() else f"incomplete {relative}")
        except OSError:
            problems.append(f"unknown {relative}")
    return problems


def entries(root, found):
    try:
        children = sorted(root.iterdir())
    except FileNotFoundError:
        if root.is_symlink():
            yield f"{root}: broken root link"
        return
    except OSError:
        yield f"{root}: unknown root"
        return
    for path in children:
        directory_name = path.name.casefold()
        if directory_name in PACKAGES:
            found[directory_name].append(path)
        # A package can declare a different skill from its directory name.
        try:
            descriptor = path / "SKILL.md"
            if not stat.S_ISREG(descriptor.stat().st_mode):
                continue
            name = skill_name(path)
            if name in PACKAGES and name != directory_name:
                found[name].append(path)
        except (FileNotFoundError, NotADirectoryError):
            continue
        except OSError:
            yield f"{path}: unknown entry"


def inspect(roots):
    found = defaultdict(list)
    errors = [error for root in roots for error in entries(root, found)]
    rows = list(errors)
    for name, package in PACKAGES.items():
        paths = found[name]
        if not paths:
            rows.append(f"{name}: " + ("unknown" if errors else "missing"))
        if len(paths) > 1:
            rows.append(f"{name}: duplicate entries")
        for path in paths:
            kind = "linked" if path.is_symlink() else "directory/copy"
            try:
                path.stat()
                issues = compare(path, package["files"])
            except FileNotFoundError:
                issues = ["broken link" if path.is_symlink() else "missing"]
            except OSError:
                issues = ["unknown"]
            if path.name != name:
                issues.append(f"alias of {name}")
            rows.append(f"{path} ({kind}): " + (", ".join(issues) or "current"))
    return rows


def package_file(source, relative):
    item = source / relative
    for path in (item, *item.parents):
        if path == ROOT:
            break
        if path.is_symlink():
            raise ValueError(f"symlink in package source: {relative}")
    if not stat.S_ISREG(item.stat().st_mode):
        raise ValueError(f"package source is not a regular file: {relative}")
    return item


def source_problems(names=PACKAGES):
    problems = []
    for name in names:
        package = PACKAGES[name]
        source = ROOT / package["source"]
        try:
            for relative in package["files"]:
                package_file(source, relative)
            if skill_name(source) != name:
                raise ValueError("skill name does not match manifest")
            issues = compare(source, package["files"])
        except (OSError, ValueError) as error:
            issues = [str(error)]
        problems.extend(f"source {name}: {issue}" for issue in issues)
    return problems


def stage_package(destination, name):
    """Copy one package and verify the copied bytes against the source manifest."""
    package = PACKAGES[name]
    source = ROOT / package["source"]
    destination.mkdir()
    for relative, digest in package["files"].items():
        source_file = package_file(source, relative)
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source_file, target)
        if sha256(target.read_bytes()).hexdigest() != digest:
            raise ValueError(f"package source hash mismatch: {name}/{relative}")
    if skill_name(destination) != name:
        raise ValueError(f"skill name does not match manifest: {name}")


def stage(destination):
    """Create an export containing only the reviewed manifest files."""
    destination.mkdir()
    for name in PACKAGES:
        stage_package(destination / name, name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roots", nargs="*", type=Path, help="direct skill roots for ONE discovery scope")
    parser.add_argument("--stage", type=Path, help="export exactly the manifest files to a new directory")
    args = parser.parse_args()
    if args.roots and args.stage is not None:
        parser.error("use installation roots or --stage")
    print(MANIFEST["product"], MANIFEST["version"])
    if args.roots:
        rows = inspect(args.roots)
        print(*rows, sep="\n")
        return int(any(not row.endswith("): current") for row in rows))
    problems = source_problems()
    if problems:
        print(*problems, sep="\n")
        return 2
    if args.stage is None:
        print("Source packages match manifest")
    else:
        try:
            stage(args.stage)
        except (OSError, ValueError) as error:
            print(f"Export failed: {error}", file=sys.stderr)
            return 2
        print(f"Staged {len(PACKAGES)} packages in {args.stage}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
