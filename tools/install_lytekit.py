"""Plan and apply local, manifest-backed Lytekit installs on POSIX."""
import argparse
from collections import defaultdict
from contextlib import contextmanager
import json
import os
from pathlib import Path
import re
import shutil
import stat
import sys
import tempfile
from uuid import uuid4
from zipfile import ZIP_DEFLATED, ZipFile

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import inspect_install as audit

RECEIPT = ".lytekit-install.json"
STATE_MARKER = "owner.json"
CLIENTS = ("codex", "claude", "antigravity")


def present(path):
    try:
        path.lstat()
        return True
    except FileNotFoundError:
        return False


def directory(path):
    return stat.S_ISDIR(path.lstat().st_mode)


def safe_path(path):
    path = Path(path).expanduser()
    if ".." in path.parts:
        raise ValueError("parent traversal is not allowed")
    path = Path(os.path.abspath(path))
    for part in (*reversed(path.parents), path):
        if part.is_symlink():
            raise ValueError(f"symlink in destination path: {part}")
        if present(part) and not directory(part):
            raise ValueError(f"not a directory: {part}")
    return path


def roots_for(args):
    home = Path.home()
    shared = home / ".agents/skills"
    private = home / ".claude/skills"
    root = safe_path(args.root or (private if args.client == "claude" else shared))
    other = [Path(p).expanduser().absolute() for p in args.also_root]
    if not args.root and args.client != "claude":
        other += [
            Path(os.environ.get("CODEX_HOME") or home / ".codex") / "skills", Path("/etc/codex/skills"),
            home / ".gemini/config/skills", home / ".gemini/antigravity-cli/skills",
            home / ".gemini/skills",
        ]
    if root == root.parent or root.is_relative_to(audit.ROOT) or any(
            root == path or path.is_relative_to(root) for path in (audit.ROOT, home.resolve())):
        raise ValueError("select a dedicated skill directory")
    state = root.with_name(".lytekit-" + root.name)
    roots = list(dict.fromkeys([root, *other]))
    if any(state.is_relative_to(p.resolve()) or p.resolve().is_relative_to(state) for p in roots):
        raise ValueError("backup and discovery directories overlap")
    return root, roots, state


def load_local(path):
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_size > 262144:
        raise ValueError("invalid local metadata file")
    return audit.read_json(path)


def write_local(path, value):
    with path.open("x", encoding="utf-8") as stream:
        json.dump(value, stream, indent=2, sort_keys=True)
        stream.write("\n")


def receipt(root, name):
    return {"format": 1, "root": str(root), "skill": name,
            "version": audit.MANIFEST["version"], "files": audit.PACKAGES[name]["files"]}


def check_receipt(value, root, name):
    if (not isinstance(value, dict) or value.get("format") != 1
            or value.get("root") != str(root) or value.get("skill") != name
            or not isinstance(value.get("version"), str)
            or not audit.VERSION.fullmatch(value["version"])
            or set(value) != {"format", "root", "skill", "version", "files"}):
        raise ValueError("invalid receipt or receipt belongs to another location")
    audit.validate_files(value["files"])


def managed(folder, root, name):
    if not directory(folder) or not present(folder / RECEIPT):
        raise ValueError("unmanaged copy or link")
    value = load_local(folder / RECEIPT)
    check_receipt(value, root, name)
    allowed_files = {Path(f) for f in value["files"]} | {Path(RECEIPT)}
    allowed_dirs = set().union(*(file.parents for file in allowed_files)) - {Path(".")}
    files, dirs = set(), set()
    for path in folder.rglob("*"):
        info = path.lstat()
        relative = path.relative_to(folder)
        if stat.S_ISDIR(info.st_mode) and stat.S_IMODE(info.st_mode) == 0o755:
            dirs.add(relative)
        elif stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and stat.S_IMODE(info.st_mode) == 0o644:
            files.add(relative)
        else:
            raise ValueError(f"modified file type or permissions: {relative}")
    if stat.S_IMODE(folder.lstat().st_mode) != 0o755:
        raise ValueError("modified package directory permissions")
    if files != allowed_files or dirs != allowed_dirs:
        raise ValueError("modified or incomplete package layout")
    if audit.compare(folder, value["files"]):
        raise ValueError("modified package bytes")
    return value


def discovery(roots):
    found = defaultdict(list)
    errors = [error for root in roots for error in audit.entries(root, found)]
    return found, errors


def plan(action, root, roots, names):
    found, errors = discovery(roots)
    changes = {}
    for name in names:
        path = root / name
        hits = found[name]
        if any(p != path for p in hits):
            reason = "duplicate or alias" if present(path) or len(hits) > 1 else "installed in another location or alias"
            errors.append(f"{name}: {reason}: {', '.join(map(str, hits))}")
            continue
        before = None
        if present(path):
            try:
                before = managed(path, root, name)
            except (OSError, ValueError) as error:
                errors.append(f"{path}: {error}")
                continue
        if action == "install" and before is not None and before != receipt(root, name):
            errors.append(f"{path}: existing managed version differs; use update")
        elif action == "update" and before is None:
            errors.append(f"{path}: missing; use install")
        else:
            after = None if action == "uninstall" else receipt(root, name)
            if before != after:
                changes[name] = dict(before=before, after=after)
    if errors:
        raise ValueError("\n".join(errors))
    return changes


def inspect(roots, root, state, names):
    found, errors = discovery(roots)
    for error in errors:
        print(error)
    issues = bool(errors)
    for name in names:
        hits = found[name]
        if not hits:
            print(f"{name}: {'unknown' if errors else 'missing'}")
            issues = True
        if len(hits) > 1:
            print(f"{name}: duplicate entries")
            issues = True
        for path in hits:
            alias = f"; alias of {name}" if path.name != name else ""
            try:
                if path.is_symlink():
                    path.stat()
                    raise ValueError("unmanaged symlink")
                if path != root / name:
                    raise ValueError("outside selected installation root")
                value = managed(path, root, name)
                label = "current" if value == receipt(root, name) else "different release"
                print(f"{path}: managed {value['version']}, {label}")
                issues |= label != "current"
            except FileNotFoundError:
                print(f"{path}: broken link or missing{alias}")
                issues = True
            except (ValueError, OSError) as error:
                problems = audit.compare(path, audit.PACKAGES[name]["files"])
                fingerprint = ", ".join(problems) or "matches release files"
                print(f"{path}: {error}; {fingerprint}{alias}")
                issues = True
    if present(state / "pending"):
        print(f"{state / 'pending'}: interrupted operation; use recover")
        issues = True
    return int(issues)


@contextmanager
def locked(root, state, create):
    if os.name != "posix":
        raise ValueError("filesystem changes require a POSIX system")
    import fcntl
    if create and not present(state):
        state.parent.mkdir(parents=True, exist_ok=True)
        state.mkdir(mode=0o700)
        write_local(state / STATE_MARKER, {"format": 1, "root": str(root)})
    safe_path(state)
    if not present(state) or load_local(state / STATE_MARKER) != {"format": 1, "root": str(root)}:
        raise ValueError("backup state is missing or belongs to another installation")
    info = state.lstat()
    if info.st_uid != os.getuid() or info.st_mode & 0o077:
        raise ValueError("backup state must be owned by you and private")
    fd = os.open(state / "lock", os.O_CREAT | os.O_WRONLY | os.O_NOFOLLOW | os.O_NONBLOCK, 0o600)
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
            raise ValueError("invalid installer lock")
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield
    finally:
        os.close(fd)


def move(source, target):
    if present(target):
        raise FileExistsError(f"destination already exists: {target}")
    source.rename(target)


def stage_managed(folder, current):
    audit.stage_package(folder, current["skill"])
    write_local(folder / RECEIPT, current)
    folder.chmod(0o755)
    for path in folder.rglob("*"):
        path.chmod(0o755 if path.is_dir() else 0o644)


def expect(path, value, root, name):
    if value is None:
        if present(path):
            raise ValueError(f"unexpected entry: {path}")
    elif not present(path) or managed(path, root, name) != value:
        raise ValueError(f"installation differs from transaction: {path}")


def transaction_check(transaction, root, committed):
    safe_path(transaction)
    for side in ("before", "after"):
        if not directory(transaction / side):
            raise ValueError("invalid transaction directory")
    data = load_local(transaction / "journal.json")
    if not isinstance(data, dict) or not data or not data.keys() <= audit.PACKAGES.keys():
        raise ValueError("invalid transaction journal")
    for name, change in data.items():
        if not isinstance(change, dict) or set(change) != {"before", "after"}:
            raise ValueError("invalid transaction change")
        old, new = change["before"], change["after"]
        if old == new:
            raise ValueError("invalid no-op transaction")
        for value in (old, new):
            if value is not None:
                check_receipt(value, root, name)
        live = root / name
        before = transaction / "before" / name
        after = transaction / "after" / name
        if committed or not present(after) and new is not None:
            expect(live, new, root, name)
            expect(before, old, root, name)
            expect(after, None, root, name)
        elif present(before):
            expect(before, old, root, name)
            expect(live, None, root, name)
            expect(after, new, root, name)
        else:
            expect(live, old, root, name)
            expect(after, new, root, name)
    return data


def recover(pending, root):
    changes = transaction_check(pending, root, committed=False)
    for name, change in reversed(list(changes.items())):
        live = root / name
        before = pending / "before" / name
        after = pending / "after" / name
        if change["after"] is not None and not present(after):
            expect(live, change["after"], root, name)
            move(live, after)
        if present(before):
            expect(before, change["before"], root, name)
            move(before, live)


def apply(root, state, changes):
    pending = state / "pending"
    scratch = Path(tempfile.mkdtemp(prefix="prepare-", dir=state))
    try:
        for name in ("before", "after"):
            (scratch / name).mkdir()
        for name, change in changes.items():
            if change["after"] is not None:
                stage_managed(scratch / "after" / name, change["after"])
        write_local(scratch / "journal.json", changes)
        move(scratch, pending)
    finally:
        if present(scratch):
            shutil.rmtree(scratch)

    try:
        for name, change in changes.items():
            dest = root / name
            expect(dest, change["before"], root, name)
            if change["before"] is not None:
                move(dest, pending / "before" / name)
            if change["after"] is not None:
                move(pending / "after" / name, dest)
        transaction_check(pending, root, committed=True)
        saved = state / ("saved-" + uuid4().hex)
        move(pending, saved)
    except (OSError, ValueError, KeyboardInterrupt):
        try:
            recover(pending, root)
            move(pending, state / ("recovered-" + uuid4().hex))
        except (OSError, ValueError, KeyboardInterrupt):
            print(f"Recovery needed: preserve {pending} and run recover after resolving conflicts.", file=sys.stderr)
        else:
            print("Apply failed; previous installation restored.", file=sys.stderr)
        raise
    print(f"Applied. Rollback transaction: {saved.name} (in {state})")


def describe(changes):
    for name, change in changes.items():
        old, new = change["before"], change["after"]
        print(f"{name}: {old['version'] if old else 'absent'} -> {new['version'] if new else 'absent'}")
    if not changes:
        print("No changes needed.")


def manage(args):
    root, roots, state = roots_for(args)
    safe_path(state)
    names = getattr(args, "skill", None) or list(audit.PACKAGES)
    if args.action == "status":
        return inspect(roots, root, state, names)
    print(f"Destination: {root}\nBackup state: {state}")
    pending = state / "pending"
    if args.action in ("recover", "rollback"):
        if args.action == "rollback":
            if not re.fullmatch(r"saved-[a-f0-9]{32}", args.transaction or ""):
                raise ValueError("provide a saved transaction ID from apply")
            selected = state / args.transaction
        else:
            selected = pending

        def restore():
            if args.action == "rollback" and present(pending):
                raise ValueError("recover the pending operation first")
            print(f"Restore from: {selected}")
            changes = transaction_check(selected, root, committed=args.action == "rollback")
            if args.action == "rollback":
                found, errors = discovery(roots)
                if errors or any(path != root / name for name, change in changes.items()
                                 if change["before"] is not None for path in found[name]):
                    raise ValueError("rollback would restore into an uncertain or duplicate discovery scope")
            describe({name: dict(before=c["after"], after=c["before"]) for name, c in changes.items()})
            if args.apply:
                if selected != pending:
                    move(selected, pending)
                recover(pending, root)
                move(pending, state / ("recovered-" + uuid4().hex))
                print("Previous installation restored.")

        if args.apply:
            with locked(root, state, create=False):
                restore()
        else:
            restore()
        return 0

    def validate():
        if present(pending):
            raise ValueError("interrupted operation; run recover first")
        changes = plan(args.action, root, roots, names)
        if any(c["before"] is not None for c in changes.values()) and not present(state):
            raise ValueError("managed installation has no backup state; review it manually")
        return changes

    changes = validate()
    problems = audit.source_problems(name for name, change in changes.items() if change["after"] is not None)
    if problems:
        raise ValueError("\n".join(problems))
    describe(changes)
    if not args.apply or not changes:
        return 0
    with locked(root, state, create=True):
        if validate() != changes:
            raise ValueError("installation changed during planning; review a new plan")
        root.mkdir(parents=True, exist_ok=True)
        if root.stat().st_dev != state.stat().st_dev:
            raise ValueError("backup state and skill root must be on the same filesystem")
        apply(root, state, changes)
    return 0


def export(args):
    dest = safe_path(args.destination)
    if present(dest):
        raise ValueError(f"export destination already exists: {dest}")
    names = args.skill or list(audit.PACKAGES)
    problems = audit.source_problems(names)
    if problems:
        raise ValueError("\n".join(problems))
    print(f"{'ZIP' if args.zip else 'Standalone'} export: {dest}")
    for name in names:
        print(name)
    if args.apply:
        dest.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix=".lytekit-export-", dir=dest.parent) as temp:
            output = Path(temp) / "export"
            output.mkdir()
            for name in names:
                folder = Path(temp) / name if args.zip else output / name
                audit.stage_package(folder, name)
                if args.zip:
                    with ZipFile(output / (name + ".zip"), "x", compression=ZIP_DEFLATED) as archive:
                        for file in sorted(audit.PACKAGES[name]["files"]):
                            archive.write(folder / file, name + "/" + file)
            move(output, dest)
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    for name in ("status", "install", "update", "uninstall", "recover", "rollback", "export"):
        cmd = commands.add_parser(name)
        if name == "export":
            cmd.add_argument("destination")
            cmd.add_argument("--zip", action="store_true", help="write one archive per skill")
        else:
            cmd.add_argument("client", choices=CLIENTS)
            cmd.add_argument("--root", help="override the client's personal skill directory")
            cmd.add_argument("--also-root", action="append", default=[], help="check another direct discovery root")
        if name not in ("recover", "rollback"):
            cmd.add_argument("--skill", choices=audit.PACKAGES, action="append")
        if name == "rollback":
            cmd.add_argument("transaction")
        if name != "status":
            cmd.add_argument("--apply", action="store_true", help="perform the displayed filesystem changes")
    args = parser.parse_args()
    print(f"{audit.MANIFEST['product']} {audit.MANIFEST['version']}")
    if not getattr(args, "apply", False) and args.action != "status":
        print("Dry run. Add --apply to make changes.")
    try:
        if getattr(args, "skill", None):
            args.skill = list(dict.fromkeys(args.skill))
        return export(args) if args.action == "export" else manage(args)
    except (OSError, ValueError, KeyboardInterrupt) as error:
        print(f"Stopped: {error or 'interrupted'}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
