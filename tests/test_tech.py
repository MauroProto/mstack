"""The copied guides of each pack: the index, the copies, and their licenses agree."""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
PACKS = ("mstack", "plan", "architect", "design", "motion", "security", "learn", "ml", "games")


class Guides(unittest.TestCase):
    pack = None

    def setUp(self):
        if self.pack is None:
            self.skipTest("base class")
        global TECH
        TECH = ROOT / "skills" / self.pack / "guides"
        self.index = "".join(path.read_text(encoding="utf-8") for path in (TECH.parent / "SKILL.md", TECH.parent / "TECH.md") if path.is_file())
        self.third = (TECH / "THIRD_PARTY.md").read_text(encoding="utf-8")
        self.folders = sorted(p.name for p in TECH.iterdir() if p.is_dir() and p.name != "licenses")

    def test_every_folder_has_a_guide_and_an_index_row(self):
        for name in self.folders:
            self.assertTrue((TECH / name / "GUIDE.md").is_file(), name)
            self.assertIn(f"`guides/{name}/GUIDE.md`", self.index, name)

    def test_every_path_in_the_index_exists(self):
        paths = re.findall(r"`(guides/[a-z0-9-]+/GUIDE\.md)`", self.index)
        # The table of tasks names guides a second time on purpose; every other table gives a guide one row.
        tables = "".join(section for section in re.split(r"(?m)^## ", self.index) if not section.startswith("Start from the task"))
        listed = re.findall(r"(?m)^\| [^|\n]+ \| `(guides/[a-z0-9-]+/GUIDE\.md)` \|", tables)
        self.assertEqual(len(listed), len(set(listed)), "a guide has two rows")
        for path in paths:
            self.assertTrue((TECH.parent / path).is_file(), path)

    def test_only_the_index_is_a_skill(self):
        self.assertEqual(list(TECH.rglob("SKILL.md")), [])

    def test_every_folder_has_a_source_row(self):
        rows = re.findall(r"(?m)^\| `([a-z0-9-]+)/` \| `[^`]+`, \[[^\]]+\]\(https://github\.com/[^)]+\) \| `[0-9a-f]{12}`, \d{4}-\d{2}-\d{2} \| (MIT|Apache-2\.0|BSD-3-Clause) \|", self.third)
        self.assertEqual(sorted(name for name, _ in rows), self.folders)

    def test_license_files_named_are_the_files_present(self):
        named = {n for n in re.findall(r"`licenses/([^`]+)`", self.third) if not n.startswith("NOTICE-")}
        present = {p.name for p in (TECH / "licenses").iterdir() if not p.name.startswith("NOTICE-")}
        self.assertEqual(named, present)

    def test_modified_apache_copies_say_so(self):
        for name, changed in re.findall(r"(?m)^\| `([a-z0-9-]+)/` \|[^\n]*\| Apache-2\.0 \| \d+ \| `SKILL\.md` is renamed `GUIDE\.md`\.( [^|\n]+)? \|$", self.third):
            if changed:
                self.assertIn("Modified by mstack", (TECH / name / "GUIDE.md").read_text(encoding="utf-8"), name)

    def test_removed_orders_stay_removed(self):
        banned = {
            "shadcn/GUIDE.md": ["!`npx", "allowed-tools:"],
            "playwright-cli/GUIDE.md": ["allowed-tools:"],
            "animate-expo/GUIDE.md": ["respond only with"],
            "ask-sonner/GUIDE.md": ["respond only with"],
            "astryx/GUIDE.md": ["npm i -g"],
            "modern-web-guidance/GUIDE.md": ["retrieve \"<id>\"", "MANDATORY", "legacy-scan <path>"],
            "gsap-react/GUIDE.md": ["recommend GSAP", "Recommend GSAP"],
            "gsap-scrolltrigger/GUIDE.md": ["recommend GSAP", "Max.max"],
        }
        for path, phrases in banned.items():
            if not (TECH / path).is_file():
                continue
            text = (TECH / path).read_text(encoding="utf-8")
            for phrase in phrases:
                self.assertNotIn(phrase, text, f"{path}: {phrase}")

    def test_no_symlinks_or_archives(self):
        for path in TECH.rglob("*"):
            self.assertFalse(path.is_symlink(), path)
            self.assertNotIn(path.suffix, {".zip", ".tar", ".gz"}, path)


for _pack in PACKS:
    globals()[f"Guides_{_pack}"] = type(f"Guides_{_pack}", (Guides,), {"pack": _pack})


class Whole(unittest.TestCase):
    def test_every_copied_skill_is_in_exactly_one_pack(self):
        names = [p.name for pack in PACKS for p in (ROOT / "skills" / pack / "guides").iterdir() if p.is_dir() and p.name != "licenses"]
        self.assertEqual(len(names), len(set(names)))
        self.assertEqual(len(names), 116)
        self.assertFalse((ROOT / "skills" / "tech").exists())


if __name__ == "__main__":
    unittest.main()
