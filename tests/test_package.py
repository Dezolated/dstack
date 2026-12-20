"""Run with python -m unittest discover -s tests from the repository root."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILLS = {"dstack-prompt", "dstack-fix", "dstack-standards"}


def snapshot(folder):
    return {p.relative_to(folder): p.read_bytes() for p in folder.rglob("*") if p.is_file()}


class PackageTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name)

    def run_setup(self, *args, source=ROOT, success=True):
        result = subprocess.run(
            [sys.executable, "-X", "utf8", source / "project_setup.py", *args],
            capture_output=True, text=True, encoding="utf-8",
        )
        self.assertEqual(result.returncode, 0 if success else 1, result.stdout + result.stderr)
        return result.stdout if success else result.stderr

    def test_inventory_and_examples(self):
        self.run_setup("--check")
        self.assertEqual({p.parent.name for p in (ROOT / "skills").rglob("SKILL.md")}, SKILLS)
        docs = [ROOT / "START-HERE.md", *(ROOT / "examples").glob("*.md")]
        invoked = set()
        for path in docs:
            doc = path.read_text(encoding="utf-8")
            invoked.update(re.findall(r"\$(?:dstack:)?(dstack-[a-z-]+)", doc))
            for link in re.findall(r"\]\(([^)]+)\)", doc):
                if "://" not in link:
                    self.assertTrue((path.parent / link).is_file(), link)
        self.assertEqual(invoked, SKILLS)

    def test_plugin_metadata(self):
        manifests = [json.loads((ROOT / path).read_bytes()) for path in (
            "plugin.json", ".claude-plugin/plugin.json", "gemini-extension.json",
        )]
        self.assertEqual({m["name"] for m in manifests}, {"dstack"})
        self.assertEqual(len({m["version"] for m in manifests}), 1)
        self.assertEqual(len({m["description"] for m in manifests}), 1)
        for path in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
            marketplace = json.loads((ROOT / path).read_bytes())
            self.assertEqual([p["name"] for p in marketplace["plugins"]], ["dstack"])

    def test_preview_install_and_repeat(self):
        for agent, directory in (("codex", ".agents"), ("gemini-cli", ".agents"),
                                 ("claude-code", ".claude")):
            with self.subTest(agent=agent):
                project = self.project / agent
                project.mkdir()
                args = (project, "--agent", agent)
                self.run_setup("--preview", *args)
                self.assertEqual(list(project.iterdir()), [])
                self.run_setup("--install", *args)
                self.assertEqual(snapshot(project / directory / "skills"), snapshot(ROOT / "skills"))
                self.assertIn("3 unchanged", self.run_setup("--install", *args))

    def test_local_edit_blocks_entire_install(self):
        folder = self.project / ".agents/skills/dstack-standards"
        shutil.copytree(ROOT / "skills/dstack-standards", folder)
        (folder / "SKILL.md").write_text("Local notes", encoding="utf-8")
        before = snapshot(self.project)
        error = self.run_setup("--upgrade", self.project, success=False)
        self.assertIn("Local changes", error)
        self.assertEqual(snapshot(self.project), before)

    def test_duplicate_skill_in_another_folder(self):
        folder = self.project / ".agents/skills/custom"
        shutil.copytree(ROOT / "skills/dstack-prompt", folder)
        before = snapshot(self.project)
        error = self.run_setup("--install", self.project, success=False)
        self.assertIn("Duplicate skill", error)
        self.assertEqual(snapshot(self.project), before)

    def test_damaged_package_cannot_install(self):
        source = self.project / "package"
        for name in [*json.loads((ROOT / "checksums.json").read_bytes()), "checksums.json"]:
            (source / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, source / name)
        target = self.project / "target"
        target.mkdir()
        for name in SKILLS:
            with self.subTest(skill=name):
                path = source / "skills" / name / "SKILL.md"
                original = path.read_bytes()
                path.write_bytes(original + b"changed")
                error = self.run_setup("--install", target, source=source, success=False)
                self.assertIn("Changed file", error)
                self.assertEqual(list(target.iterdir()), [])
                path.write_bytes(original)
