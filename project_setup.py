"""Verify dstack, install project skills or upgrade an existing 1.x project."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import sys
import os
import tempfile

BASE = Path(__file__).resolve().parent
PASSIVE = {"dstack-standards"}
LEGACY_NAMES = {
    "dstack-prompt": "craft-master-prompt",
    "dstack-fix": "stabilize-implementation",
    "dstack-standards": "maintain-craft-standards",
}
NAMES = sorted(LEGACY_NAMES)
FILES = ("SKILL.md", "agents/openai.yaml")


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def verify():
    manifest = json.loads((BASE / "plugin.json").read_text(encoding="utf-8"))
    check(manifest["name"] == "dstack", "Unexpected package name")
    paths = [
        "START-HERE.md", "plugin.json", "project_setup.py", "examples/transfer.md",
        "examples/modes.md", "v1-files.json", ".agents/plugins/marketplace.json",
        ".claude-plugin/marketplace.json", ".claude-plugin/plugin.json", "gemini-extension.json",
    ]
    check({p.name for p in (BASE / "skills").iterdir() if p.is_dir()} == set(NAMES),
          "Unexpected or missing skill directory")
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
        check(body.startswith(f"---\nname: {name}\ndescription: ") and "\n---\n" in body,
              f"Invalid skill header: {name}")
        policy = str(name in PASSIVE).lower()
        check(f"  allow_implicit_invocation: {policy}" in ui.splitlines() and "$" + name in ui,
              f"Invalid invocation metadata: {name}")
        if name in {"dstack-fix", "dstack-standards"}:
            check(all(key in body for key in ("DSTACK_STANDARDS.md", "DSTACK_STATE.md", "dstack mode:")),
                  f"Missing project guidance: {name}")
        if name == "dstack-fix":
            check("--guided" in body and "--freestyle" in body, "Missing repair modes")
    print(f"Verified {len(NAMES)} skills, invocation policies and file checksums.")


def legacy_files(folder, hashes):
    """Recognize unmodified Craft Framework skills that have a current equivalent."""
    if not folder.is_dir() or folder.resolve() != folder:
        return {}
    found = {}
    legacy_note = False
    for file in FILES:
        path = folder / file
        if path.is_file() and path.resolve() == path:
            data = path.read_bytes()
            if file == "SKILL.md":
                legacy_note = b"CRAFT_STANDARDS.md" in data or b"Craft mode:" in data
            if hashlib.sha256(data).hexdigest() in hashes[f"skills/{folder.name}/{file}"]:
                found[file] = data
    if found or legacy_note:
        check(len(found) == len(FILES), f"Edited or missing legacy files. Review {folder}")
        check(set(folder.iterdir()) == {folder / "SKILL.md", folder / "agents"}
              and set((folder / "agents").iterdir()) == {folder / FILES[1]},
              f"Extra files in a legacy skill. Review {folder}")
    return found


def install(project, preview, upgrade, agent):
    root = project.expanduser().resolve(strict=True)
    check(root.is_dir(), "Choose an existing project directory.")
    dest = root / (".claude" if agent == "claude-code" else ".agents") / "skills"
    for folder in (dest.parent, dest):
        check(folder.resolve() == folder and (not folder.exists() or folder.is_dir()),
              f"Expected an ordinary directory: {folder}")
    old = json.loads((BASE / "v1-files.json").read_text(encoding="utf-8"))
    missing, updates = [], {}
    unchanged = 0
    for name in NAMES:
        folder = dest / name
        check(folder.resolve() == folder, f"Linked destination: {folder}")
        legacy = dest / LEGACY_NAMES[name]
        previous = legacy_files(legacy, old)
        if previous:
            check(not folder.exists(), f"Both versions present. Review {legacy} and {folder}")
            updates[name] = previous
            continue
        if not folder.exists():
            missing.append(name)
            continue
        check(folder.is_dir(), f"Conflict: {folder}")
        for file in FILES:
            target = folder / file
            check(target.is_file() and target.resolve() == target,
                  f"Missing or linked file. No changes made. Review {target}")
            check(target.read_bytes() == (BASE / "skills" / name / file).read_bytes(),
                  f"Local changes or unknown version. No changes made. Review {target}")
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
    check(upgrade or not updates, "Version 1.x files found. Use --upgrade PROJECT. No changes made.")
    dest.mkdir(parents=True, exist_ok=True)
    created_files, created_dirs, changed, renamed = [], [], [], []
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
        for name, changes in updates.items():
            legacy = dest / LEGACY_NAMES[name]
            folder = dest / name
            check(legacy_files(legacy, old) == changes and not folder.exists(),
                  f"Changed during setup. Review {legacy}")
            legacy.rename(folder)
            renamed.append((legacy, folder))
            for file, previous in changes.items():
                path = folder / file
                new = (BASE / "skills" / name / file).read_bytes()
                replace_checked(path, previous, new)
                changed.append((path, previous, new))
    except (OSError, ValueError):
        for path, previous, new in reversed(changed):
            replace_checked(path, new, previous)
        for legacy, folder in reversed(renamed):
            folder.rename(legacy)
        for path, data in reversed(created_files):
            if not path.is_symlink() and path.read_bytes() == data:
                path.unlink()
        for directory in reversed(created_dirs):
            if not any(directory.iterdir()):
                directory.rmdir()
        raise
    print("dstack installed. Select a project skill by name.")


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
    parser.add_argument("--agent", choices=("codex", "gemini-cli", "claude-code"), default="codex",
                        help="Codex and Gemini CLI share .agents/skills. Claude Code uses .claude/skills.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Verify package only (default)")
    mode.add_argument("--preview", type=Path, metavar="PROJECT", help="Inspect a target without writing")
    mode.add_argument("--install", type=Path, metavar="PROJECT", help="Install project skills")
    mode.add_argument("--upgrade", type=Path, metavar="PROJECT",
                      help="Install dstack and migrate recognized, unmodified 1.x skill folders")
    args = parser.parse_args()
    verify()
    project = args.preview or args.install or args.upgrade
    if project:
        install(project, bool(args.preview), bool(args.upgrade), args.agent)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError) as error:
        sys.exit(f"Stopped: {error}")
