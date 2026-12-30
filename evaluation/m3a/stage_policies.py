"""Export or verify the exact policy bytes assigned to one trial arm."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[2]


def prepare(destination, arm, operation):
    manifest = Path(__file__).with_name("manifest-baseline.json" if arm == "A" else "manifest-revised.json")
    expected = {}
    for name, package in json.loads(manifest.read_text())["packages"].items():
        for path, digest in package["files"].items():
            target = destination / name / path
            expected[target] = digest
            if operation == "stage":
                source = (Path(package["source"]) / path).as_posix()
                data = (subprocess.check_output(["git", "show", f"7c6ee0b:{source}"], cwd=ROOT)
                        if arm == "A" else (ROOT / source).read_bytes())
                target.parent.mkdir(exist_ok=True, parents=True)
                with target.open("xb") as file:
                    file.write(data)
    entries = list(destination.rglob("*"))
    if (destination.is_symlink() or any(p.is_symlink() for p in entries)
            or {p for p in entries if p.is_file()} != set(expected)):
        sys.exit("unexpected policy contents")
    for path, digest in expected.items():
        if sha256(path.read_bytes()).hexdigest() != digest:
            sys.exit(f"wrong policy hash for {path.name}")
    print(f"Arm {arm}: {len(expected)} policy files match manifest")


if __name__ == "__main__":
    folder, arm, operation = sys.argv[1:]
    prepare(Path(folder), arm, operation)
