"""Checks on the mstack base skill as a reader meets it: every pointer resolves, the rules
have one wording, every adapted file is credited, and the page marks as done only what exists.

Run with: python3 -B -m unittest discover -s tests"""
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "skills" / "mstack"
MODULES = BASE / "modules"
SKILL = (BASE / "SKILL.md").read_text(encoding="utf-8")
THIRD_PARTY = (BASE / "THIRD_PARTY.md").read_text(encoding="utf-8")


def frontmatter(text):
    block = re.match(r"---\n(.*?)\n---\n", text, re.S).group(1)
    return dict(line.split(": ", 1) for line in block.splitlines())


class Manifest(unittest.TestCase):
    def test_plugin_manifest_names_the_plugin(self):
        manifest = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["name"], "mstack")
        self.assertRegex(manifest["version"], r"^\d+\.\d+\.\d+$")
        self.assertTrue(manifest["description"])


class SkillFile(unittest.TestCase):
    def test_frontmatter_lets_the_agent_reach_the_skill(self):
        meta = frontmatter(SKILL)
        self.assertEqual(meta["name"], "mstack")
        self.assertLessEqual(len(meta["description"]), 1024)
        self.assertNotIn("disable-model-invocation", meta)

    def test_single_source_for_global_rules(self):
        rules = (BASE / "RULES.md").read_text(encoding="utf-8")
        self.assertIn("`RULES.md`", SKILL)
        for paragraph in rules.split("\n\n"):
            if len(paragraph) > 80:
                self.assertNotIn(paragraph, SKILL)

    def test_global_scope_and_integrity(self):
        rules = (BASE / "RULES.md").read_text(encoding="utf-8").lower()
        for signal in ("read-only", "secrets", "unrelated work", "only when asked",
                       "destructive", "delegate", "push", "install", "spend", "verification"):
            self.assertIn(signal, rules)

    def test_every_module_it_names_exists(self):
        named = re.findall(r"`(modules/[\w-]+\.md)`", SKILL)
        self.assertEqual(len(named), len(set(named)))
        for relative in named:
            self.assertTrue((BASE / relative).is_file(), relative)

    def test_every_module_can_be_reached(self):
        pending = re.findall(r"`modules/([\w-]+\.md)`", SKILL)
        reachable = set()
        while pending:
            name = pending.pop()
            if name in reachable:
                continue
            reachable.add(name)
            text = (MODULES / name).read_text(encoding="utf-8")
            pending.extend(n for n in re.findall(r"`([\w-]+\.md)`", text)
                           if (MODULES / n).is_file())
        self.assertEqual({m.name for m in MODULES.glob("*.md")}, reachable)

class ModuleFiles(unittest.TestCase):
    def test_relative_paths_resolve(self):
        for module in MODULES.glob("*.md"):
            text = module.read_text(encoding="utf-8")
            for relative in re.findall(r"(\.\./[\w./-]+\.\w+)", text):
                self.assertTrue((MODULES / relative).resolve().is_file(), f"{module.name}: {relative}")
            for sibling in re.findall(r"`([\w-]+\.md)`", text):
                if sibling not in ("AGENTS.md", "CLAUDE.md", "GEMINI.md", "CONSTRAINTS.md"):
                    self.assertTrue((MODULES / sibling).is_file(), f"{module.name}: {sibling}")

    def test_nothing_orders_what_the_rules_forbid(self):
        forbidden = ["@latest", "subagent", "sub-agent", "git commit", "git push", "npm install", "pip install",
                     "npx ", "curl -fsSL", "principle skill", "disable-model-invocation"]
        for module in MODULES.glob("*.md"):
            text = module.read_text(encoding="utf-8").lower()
            for phrase in forbidden:
                self.assertNotIn(phrase, text, f"{module.name}: {phrase}")

    def test_every_module_is_credited(self):
        for module in MODULES.glob("*.md"):
            last_line = module.read_text(encoding="utf-8").rstrip().splitlines()[-1]
            if last_line.startswith("Written for mstack"):
                continue
            self.assertTrue(last_line.startswith("Adapted from"), module.name)
            self.assertIn("../THIRD_PARTY.md", last_line, module.name)
            self.assertIn(f"`modules/{module.name}`", THIRD_PARTY, module.name)

    def test_scripts_are_credited(self):
        for script in (BASE / "scripts").iterdir():
            self.assertIn(f"`scripts/{script.name}`", THIRD_PARTY, script.name)
            self.assertIn("THIRD_PARTY.md", script.read_text(encoding="utf-8"), script.name)


class Licenses(unittest.TestCase):
    def test_every_license_named_exists_and_every_file_is_named(self):
        named = set(re.findall(r"`licenses/([\w.-]+)`", THIRD_PARTY))
        on_disk = {path.name for path in (BASE / "licenses").iterdir()}
        self.assertEqual(named, on_disk)

    def test_every_source_row_has_a_commit_or_version_a_date_and_a_license(self):
        rows = [line for line in THIRD_PARTY.splitlines() if line.startswith("| `")]
        self.assertGreaterEqual(len(rows), 20)
        for row in rows:
            cells = [cell.strip() for cell in row.strip("|").split("|")]
            self.assertRegex(cells[2], r"^(`[0-9a-f]{12}`, \d{4}-\d{2}-\d{2}|version \d+\.\d+\.\d+)$", row[:60])
            self.assertRegex(cells[3], r"^(MIT|Apache-2\.0)", row[:60])

    def test_mit_and_apache_texts_are_the_real_ones(self):
        for path in (BASE / "licenses").iterdir():
            text = path.read_text(encoding="utf-8")
            if path.name.startswith("MIT-"):
                self.assertIn("Permission is hereby granted, free of charge", text, path.name)
                self.assertRegex(text, r"Copyright \(c\) \d{4}", path.name)
            elif path.name.startswith("Apache-2.0-"):
                self.assertIn("Apache License", text, path.name)
                self.assertIn("END OF TERMS AND CONDITIONS", text, path.name)


@unittest.skipUnless(shutil.which("node") and (ROOT / "web" / "data.js").is_file(), "needs node and the local page, which the repository does not ship")
class Page(unittest.TestCase):
    def test_every_skill_marked_done_points_at_a_file_that_exists(self):
        script = (
            "const w={};require('vm').runInNewContext(require('fs').readFileSync(process.argv[1],'utf8'),{window:w});"
            "console.log(JSON.stringify(w.MSTACK_DATA.branches.flatMap(b=>b.skills)"
            ".filter(s=>s.status==='done').map(s=>[s.id,s.path||''])))"
        )
        result = subprocess.run(["node", "-e", script, str(ROOT / "web" / "data.js")], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        done = json.loads(result.stdout)
        self.assertGreaterEqual(len(done), 12)
        for skill_id, path in done:
            self.assertTrue(path and (ROOT / path).is_file(), f"{skill_id}: {path!r}")


if __name__ == "__main__":
    unittest.main()
