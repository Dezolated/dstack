"""Verify dstack and install its skills into a project."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import sys

BASE = Path(__file__).resolve().parent
NAMES = ("dstack-prompt", "dstack-roadmap")
FILES = ("SKILL.md", "agents/openai.yaml")
PACKAGE = (
    "START-HERE.md", "plugin.json", "project_setup.py", ".agents/plugins/marketplace.json",
    ".claude-plugin/marketplace.json", ".claude-plugin/plugin.json", "gemini-extension.json",
)


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def verify():
    manifest = json.loads((BASE / "plugin.json").read_text(encoding="utf-8"))
    check(manifest["name"] == "dstack", "Unexpected package name")
    check({p.name for p in (BASE / "skills").iterdir() if p.is_dir()} == set(NAMES),
          "Unexpected or missing skill directory")
    paths = [*PACKAGE, *(f"skills/{name}/{file}" for name in NAMES for file in FILES)]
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
        check("  allow_implicit_invocation: false" in ui.splitlines() and "$" + name in ui,
              f"Invalid invocation metadata: {name}")
    print(f"Verified {len(NAMES)} skill(s), invocation policies and file checksums.")


def install(project, preview, agent):
    root = project.expanduser().resolve(strict=True)
    check(root.is_dir(), "Choose an existing project directory.")
    dest = root / (".claude" if agent == "claude-code" else ".agents") / "skills"
    for folder in (dest.parent, dest):
        check(folder.resolve() == folder and (not folder.exists() or folder.is_dir()),
              f"Expected an ordinary directory: {folder}")
    missing = []
    unchanged = 0
    for name in NAMES:
        folder = dest / name
        check(folder.resolve() == folder, f"Linked destination: {folder}")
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
    print(f"{dest} — {len(missing)} new, {unchanged} unchanged")
    if preview or not missing:
        print("No changes made.")
        return
    dest.mkdir(parents=True, exist_ok=True)
    created_files, created_dirs = [], []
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
    except OSError:
        for path, data in reversed(created_files):
            if not path.is_symlink() and path.read_bytes() == data:
                path.unlink()
        for directory in reversed(created_dirs):
            if not any(directory.iterdir()):
                directory.rmdir()
        raise
    print("dstack installed. Select a project skill by name.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent", choices=("codex", "gemini-cli", "claude-code"), default="codex",
                        help="Codex and Gemini CLI share .agents/skills. Claude Code uses .claude/skills.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Verify package only (default)")
    mode.add_argument("--preview", type=Path, metavar="PROJECT", help="Inspect a target without writing")
    mode.add_argument("--install", type=Path, metavar="PROJECT", help="Install project skills")
    args = parser.parse_args()
    verify()
    project = args.preview or args.install
    if project:
        install(project, bool(args.preview), args.agent)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError) as error:
        sys.exit(f"Stopped: {error}")
