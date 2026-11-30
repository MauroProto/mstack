import pathlib
import re
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


class InstallScript(unittest.TestCase):
    def setUp(self):
        self.text = (ROOT / "install.sh").read_text(encoding="utf-8")

    def test_syntax(self):
        subprocess.run(["bash", "-n", str(ROOT / "install.sh")], check=True)

    def test_links_every_skill(self):
        listed = re.search(r'(?m)^SKILLS="([^"]+)"$', self.text).group(1).split()
        present = sorted(p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md"))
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


if __name__ == "__main__":
    unittest.main()
