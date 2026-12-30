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
MANIFEST = json.loads((ROOT / "lytekit.json").read_text(encoding="utf-8"))
PACKAGES = MANIFEST["packages"]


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
        if path.name in PACKAGES:
            found[path.name].append(path)
            continue
        # Inspect only the frontmatter of other direct entries to detect aliases.
        try:
            descriptor = path / "SKILL.md"
            if not stat.S_ISREG(descriptor.stat().st_mode):
                continue
            with descriptor.open("rb") as stream:
                header = stream.read(4096).decode("utf-8", errors="replace").split("---", 2)
            if len(header) != 3 or header[0].strip():
                continue
            name = re.search(r"""^name:\s*['"]?([a-z0-9-]+)['"]?\s*$""", header[1], re.M)
            if name and name[1] in PACKAGES:
                found[name[1]].append(path)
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


def source_problems():
    problems = []
    for name, package in PACKAGES.items():
        for issue in compare(ROOT / package["source"], package["files"]):
            problems.append(f"source {name}: {issue}")
    return problems


def stage(destination):
    """Create an export containing only the reviewed manifest files."""
    destination.mkdir()
    for name, package in PACKAGES.items():
        for relative in package["files"]:
            target = destination / name / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / package["source"] / relative, target)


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
        except OSError as error:
            print(f"Export failed: {error}", file=sys.stderr)
            return 2
        print(f"Staged {len(PACKAGES)} packages in {args.stage}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
