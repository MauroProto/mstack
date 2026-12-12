"""Exercise the generator without touching real checkouts or published guides."""
from contextlib import redirect_stdout
import importlib.util
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "tools/vendor_tech.py"


class Vendor(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        spec = importlib.util.spec_from_file_location("vendor_tech", SCRIPT)
        v = self.v = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(v)
        v.SKILLS_DIR = self.root / "skills"
        v.PACKS = {"a": ["one"], "b": ["two"]}
        v.PACK_OF = {"one": "a", "two": "b"}
        v.REPOS = {"src": ("example/tool", "MIT", "LICENSE")}
        v.git = lambda *args: "0123456789abcdef 2026-01-01"
        v.SKILLS = {}
        (self.root / "src").mkdir()
        (self.root / "src/LICENSE").write_text("license")
        for name, pack in v.PACK_OF.items():
            v.SKILLS[name] = ("src", name, [v.sub("GUIDE.md", "old", "new")], "Change.")
            (self.root / "src" / name).mkdir()
            (self.root / "src" / name / "SKILL.md").write_text("old")
            out = v.SKILLS_DIR / pack / "guides" / name
            out.mkdir(parents=True)
            (out / "GUIDE.md").write_text("published")
        self.before = self.files()

    def files(self):
        return {p.relative_to(self.v.SKILLS_DIR): p.read_bytes()
                for p in self.v.SKILLS_DIR.rglob("*") if p.is_file()}

    def build(self, *args):
        with patch.object(sys, "argv", [str(SCRIPT), "--src", str(self.root), *args]), redirect_stdout(io.StringIO()):
            self.v.main()

    def test_missing_source_keeps_all_packs(self):
        (self.root / "src/LICENSE").unlink()
        with self.assertRaises((FileNotFoundError, SystemExit)):
            self.build()
        self.assertEqual(self.files(), self.before)

    def test_changed_source_preserves_full_and_partial_outputs(self):
        (self.root / "src/two/SKILL.md").write_text("different")
        for opts in ((), ("--only", "two")):
            with self.assertRaises(SystemExit):
                self.build(*opts)
            self.assertEqual(self.files(), self.before)

    def test_partial_preserves_unrelated_files_and_provenance(self):
        self.build()
        snapshot = self.files()
        self.assertEqual(snapshot[Path("b/guides/two/GUIDE.md")], b"new")
        (self.root / "src/two/SKILL.md").write_text("old again")
        self.build("--only", "two")
        snapshot[Path("b/guides/two/GUIDE.md")] = b"new again"
        self.assertEqual(self.files(), snapshot)

    def test_failed_publish_rolls_back_both_packs(self):
        rename = Path.rename
        def fail_second(src, dst):
            if dst == self.v.SKILLS_DIR / "b/guides" and (src / "two/GUIDE.md").read_text() == "new":
                raise OSError("failed second replacement")
            return rename(src, dst)
        with patch.object(Path, "rename", fail_second), self.assertRaises(OSError):
            self.build()
        self.assertEqual(self.files(), self.before)
