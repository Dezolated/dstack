"""Offline verifier and project installer and safe 1.0 updater for Craft Framework."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import sys
import os
import tempfile

BASE = Path(__file__).resolve().parent
PASSIVE = {"maintain-project-state", "maintain-craft-standards"}
NAMES = sorted(PASSIVE | {"guided", "freestyle", "craft-master-prompt", "craft-roadmap", "extract-vertical-slice",
                         "integrate-feature", "refine-feature", "stabilize-implementation",
                         "evaluate-outcome"})
FILES = ("SKILL.md", "agents/openai.yaml")


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def verify():
    manifest = json.loads((BASE / "plugin.json").read_text(encoding="utf-8"))
    check(manifest["name"] == "craft-framework", "Unexpected package name")
    paths = ["START-HERE.md", "plugin.json", "project_setup.py", "examples/transfer.md", "examples/modes.md", "v1-files.json"]
    paths += [f"skills/{name}/{file}" for name in NAMES for file in FILES]
    checksums = json.loads((BASE / "checksums.json").read_text(encoding="utf-8"))
    check(set(paths) == set(checksums), "Unexpected file list")
    for path in paths:
        f = BASE / path
        check(f.resolve() == f and f.is_file(), f"Missing or linked file: {path}")
        check(hashlib.sha256(f.read_bytes()).hexdigest() == checksums[path], f"Changed file: {path}")
    for name in NAMES:
        folder = BASE / "skills" / name
        body = (folder / FILES[0]).read_text(encoding="utf-8")
        ui = (folder / FILES[1]).read_text(encoding="utf-8")
        check(body.startswith("---\nname: " + name + "\n") and "CRAFT_STANDARDS.md" in body and "Craft mode:" in body, name)
        check("allow_implicit_invocation: " + str(name in PASSIVE).lower() in ui, name)
        check("$" + name in ui, name)
        if name not in PASSIVE:
            check("--guided" in body and "--freestyle" in body, name)
    print("Verified 11 skills, modes, memory links, invocation policies and file checksums.")


def install(project, preview, upgrade):
    root = project.expanduser().resolve(strict=True)
    check(root.is_dir(), "Choose an existing project directory.")
    dest = root / ".agents" / "skills"
    for folder in (dest.parent, dest):
        check(not folder.is_symlink() and (not folder.exists() or folder.is_dir()),
              f"Expected an ordinary directory: {folder}")
    old = json.loads((BASE / "v1-files.json").read_text(encoding="utf-8"))
    missing, updates = [], {}
    unchanged = 0
    for name in NAMES:
        folder = dest / name
        check(not folder.is_symlink(), f"Linked destination: {folder}")
        if not folder.exists():
            missing.append(name)
            continue
        check(folder.is_dir() and not (folder / "agents").is_symlink(), f"Conflict: {folder}")
        changes = {}
        for file in FILES:
            target = folder / file
            check(target.is_file() and not target.is_symlink(),
                  f"Missing or linked file. No changes made. Review {target}")
            current = target.read_bytes()
            new = (BASE / "skills" / name / file).read_bytes()
            if current != new:
                check(hashlib.sha256(current).hexdigest() == old.get(f"skills/{name}/{file}"),
                      f"Local changes or unknown version. No changes made. Review {target}")
                changes[target] = (current, new)
        if changes:
            updates[name] = changes
        else:
            unchanged += 1
    if dest.exists():
        for other in dest.iterdir():
            if other.name in NAMES or other.is_symlink() or not other.is_dir():
                continue
            doc = other / "SKILL.md"
            if doc.is_file() and not doc.is_symlink():
                m = re.search(r"""(?m)^name:\s*['"]?([a-z0-9-]+)['"]?\s*$""",
                              doc.read_text(encoding="utf-8")[:4096])
                check(not m or m.group(1) not in NAMES, f"Duplicate skill in {other}")
    print(f"{dest} — {len(missing)} new, {len(updates)} upgradable, {unchanged} unchanged")
    if preview or not (missing or updates):
        print("No changes made.")
        return
    check(upgrade or not updates, "Version 1.0 files found. Use --upgrade PROJECT. No changes made.")
    dest.mkdir(parents=True, exist_ok=True)
    created_files, created_dirs, changed = [], [], []
    try:
        for name in missing:
            folder = dest / name
            for directory in (folder, folder / "agents"):
                directory.mkdir()
                created_dirs.append(directory)
            for file in FILES:
                data = (BASE / "skills" / name / file).read_bytes()
                with (folder / file).open("xb") as target:
                    target.write(data)
                created_files.append((folder / file, data))
        for changes in updates.values():
            for path, (previous, new) in changes.items():
                replace_checked(path, previous, new)
                changed.append((path, previous, new))
    except (OSError, ValueError):
        for path, previous, new in reversed(changed):
            replace_checked(path, new, previous)
        for path, data in reversed(created_files):
            if not path.is_symlink() and path.read_bytes() == data:
                path.unlink()
        for directory in reversed(created_dirs):
            if not any(directory.iterdir()):
                directory.rmdir()
        raise
    print("Craft Framework 1.1 installed. Select a project skill by name.")


def replace_checked(path, expected, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        temp = Path(handle.name)
        try:
            handle.write(data)
        except OSError:
            handle.close()
            temp.unlink(missing_ok=True)
            raise
    try:
        temp.chmod(path.stat().st_mode & 0o777)
        check(path.resolve() == path and path.read_bytes() == expected,
              f"Changed during setup. Review {path}")
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Verify package only (default)")
    mode.add_argument("--preview", type=Path, metavar="PROJECT", help="Inspect a target without writing")
    mode.add_argument("--install", type=Path, metavar="PROJECT", help="Install into PROJECT/.agents/skills")
    mode.add_argument("--upgrade", type=Path, metavar="PROJECT",
                      help="Install 1.1 and update only recognized, unchanged 1.0 files")
    args = parser.parse_args()
    verify()
    project = args.preview or args.install or args.upgrade
    if project:
        install(project, bool(args.preview), bool(args.upgrade))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError) as error:
        sys.exit(f"Stopped: {error}")
