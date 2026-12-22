"""The written packs: the index, the modules, and their sources agree."""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
PACKS = [p for p in ("plan", "architect", "security", "design", "motion", "learn", "ml", "games") if (ROOT / "skills" / p / "SKILL.md").is_file()]


def index_of(base):
    """The text an agent is routed by: SKILL.md, and TECH.md in a pack that splits its index in two."""
    return "".join(path.read_text(encoding="utf-8") for path in (base / "SKILL.md", base / "TECH.md") if path.is_file())


class Packs(unittest.TestCase):
    def test_design_has_a_short_entry_point(self):
        base = ROOT / "skills" / "design"
        first = (base / "SKILL.md").read_text(encoding="utf-8")
        self.assertLess(len(first.split()), 700)
        self.assertIn("`TECH.md`", first)
        self.assertTrue((base / "TECH.md").is_file())

    def test_entry_points_and_optional_indexes(self):
        for pack in ["mstack", *PACKS]:
            base = ROOT / "skills" / pack
            entry = (base / "SKILL.md").read_text(encoding="utf-8")
            self.assertLess(len(entry.encode("utf-8")), 2600, pack)
            self.assertEqual("`TECH.md`" in entry, (base / "TECH.md").is_file(), pack)
            for file in [base / "SKILL.md", base / "TECH.md"]:
                if not file.is_file():
                    continue
                for target in re.findall(r"`((?:modules|guides)/[a-z0-9./-]+\.md)`",
                                         file.read_text(encoding="utf-8")):
                    self.assertTrue((base / target).is_file(), f"{pack}: {target}")

    def test_documented_counts_and_routes(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        total = [0, 0]
        for pack in ["mstack", *PACKS]:
            base = ROOT / "skills" / pack
            modules = len(list((base / "modules").glob("*.md")))
            guides = len(list((base / "guides").glob("*/GUIDE.md")))
            total[0] += modules
            total[1] += guides
            self.assertRegex(readme, rf"(?m)^\| .*?\(skills/{pack}/SKILL.md\) .*?\| {modules + guides} \|$")
        self.assertIn(f"{total[0]} modules and {total[1]} guides", readme)

    def test_index_and_modules_agree(self):
        for pack in PACKS:
            base = ROOT / "skills" / pack
            index = index_of(base)
            named = sorted(set(re.findall(r"`modules/([a-z0-9-]+\.md)`", index)))
            present = sorted(p.name for p in (base / "modules").glob("*.md"))
            self.assertEqual(named, present, pack)

    def test_every_module_ends_with_its_sources(self):
        for pack in PACKS:
            for module in (ROOT / "skills" / pack / "modules").glob("*.md"):
                last = module.read_text(encoding="utf-8").rstrip("\n").split("\n")[-1]
                self.assertTrue(last.startswith(("Adapted from", "Written for mstack")), module)
                self.assertLessEqual(len(last.split()), 12, f"{module}: the details belong in THIRD_PARTY.md")
                if last.startswith("Adapted from"):
                    self.assertIn("../THIRD_PARTY.md", last, module)

    def test_every_adapted_file_has_a_source_row(self):
        for pack in PACKS:
            base = ROOT / "skills" / pack
            third = (base / "THIRD_PARTY.md").read_text(encoding="utf-8")
            for module in (base / "modules").glob("*.md"):
                if module.read_text(encoding="utf-8").rstrip("\n").split("\n")[-1].startswith("Adapted from"):
                    self.assertIn(f"`modules/{module.name}`", third, module)
            for row in re.findall(r"(?m)^\| `[^\n]+$", third):
                self.assertRegex(row, r"\| (`[0-9a-f]{12}`, \d{4}-\d{2}-\d{2}|version \d+\.\d+\.\d+) \| (MIT|Apache-2\.0)( \([^|]+\))? \|", row[:80])
                for path in re.findall(r"`((?:modules|scripts)/[^`]+)`", row.split("|")[1]):
                    self.assertTrue((base / path).is_file(), path)

    def test_license_files_named_are_the_files_present(self):
        for pack in PACKS:
            base = ROOT / "skills" / pack
            third = (base / "THIRD_PARTY.md").read_text(encoding="utf-8")
            named = set(re.findall(r"`licenses/([^`]+)`", third))
            present = {p.name for p in (base / "licenses").iterdir()} if (base / "licenses").is_dir() else set()
            self.assertEqual(named, present, pack)

    def test_modified_apache_sources_are_marked_in_the_file(self):
        for pack in PACKS:
            base = ROOT / "skills" / pack
            third = (base / "THIRD_PARTY.md").read_text(encoding="utf-8")
            for path in re.findall(r"(?m)^\| `(modules/[^`]+)` \|[^\n]*\| Apache-2\.0 \|", third):
                last = (base / path).read_text(encoding="utf-8").rstrip("\n").split("\n")[-1]
                self.assertIn("Apache-2.0", last, path)


if __name__ == "__main__":
    unittest.main()
