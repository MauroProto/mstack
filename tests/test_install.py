import pathlib
import re
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


def shipped_skills():
    """The skills the repository ships: the tracked ones, when this is a git checkout."""
    listed = subprocess.run(["git", "-C", str(ROOT), "ls-files", "skills/*/SKILL.md"], capture_output=True, text=True)
    if listed.returncode == 0 and listed.stdout.strip():
        return sorted(pathlib.Path(line).parent.name for line in listed.stdout.split())
    return sorted(p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md"))


class InstallScript(unittest.TestCase):
    def setUp(self):
        self.text = (ROOT / "install.sh").read_text(encoding="utf-8")

    def test_syntax(self):
        subprocess.run(["bash", "-n", str(ROOT / "install.sh")], check=True)

    def test_links_every_skill(self):
        listed = re.search(r'(?m)^SKILLS="([^"]+)"$', self.text).group(1).split()
        present = shipped_skills()
        self.assertEqual(sorted(listed), present)

    def test_dry_run_changes_nothing(self):
        import tempfile

        with tempfile.TemporaryDirectory() as home:
            (pathlib.Path(home) / ".cursor").mkdir()
            env = {"HOME": home, "PATH": "/usr/bin:/bin"}
            out = subprocess.run(["bash", str(ROOT / "install.sh"), "--dry-run", "--only", "cursor"], env=env, capture_output=True, text=True)
            self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
            self.assertIn("would be installed in: cursor", out.stdout)
            self.assertEqual(sorted(p.name for p in pathlib.Path(home).iterdir()), [".cursor"])
            self.assertEqual(list((pathlib.Path(home) / ".cursor").iterdir()), [])


class AlwaysOn(unittest.TestCase):
    """The base rules reach a session without the user naming a skill."""

    def test_hook_prints_the_rules_file(self):
        import json

        hooks = json.loads((ROOT / "hooks" / "hooks.json").read_text(encoding="utf-8"))["hooks"]
        self.assertEqual(list(hooks), ["SessionStart"])
        commands = [h["command"] for entry in hooks["SessionStart"] for h in entry["hooks"]]
        self.assertEqual(commands, ['cat "${CLAUDE_PLUGIN_ROOT}/skills/mstack/RULES.md"'])

    def test_gemini_context_file_exists(self):
        import json

        name = json.loads((ROOT / "gemini-extension.json").read_text(encoding="utf-8"))["contextFileName"]
        self.assertTrue((ROOT / name).is_file())

    def test_rule_files_carry_the_same_text(self):
        rules = (ROOT / "skills" / "mstack" / "RULES.md").read_text(encoding="utf-8")
        for name, key in (("mstack.md", "trigger: always_on"), ("mstack.mdc", "alwaysApply: true")):
            text = (ROOT / "rules" / name).read_text(encoding="utf-8")
            head, body = text.split("---\n\n", 1)
            self.assertIn(key, head, name)
            self.assertEqual(body, rules, name)

    def test_rules_route_to_every_skill(self):
        rules = (ROOT / "skills" / "mstack" / "RULES.md").read_text(encoding="utf-8")
        table = rules[rules.index("## Which mstack skill to open"):]
        routed = sorted(set(re.findall(r"(?m)\| `([a-z]+)` \|$", table)))
        present = shipped_skills()
        self.assertEqual(routed, present)

    def test_rules_file_stays_short(self):
        words = len((ROOT / "skills" / "mstack" / "RULES.md").read_text(encoding="utf-8").split())
        self.assertLess(words, 700)


if __name__ == "__main__":
    unittest.main()
