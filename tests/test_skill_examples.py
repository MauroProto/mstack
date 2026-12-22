"""Exercise the code exactly as it appears in the short skill references."""
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest

BASE = Path(__file__).resolve().parents[1] / "skills/mstack"
MODULES = BASE / "modules"
REFS = BASE / "references"


class SkillReferences(unittest.TestCase):
    def test_swift_and_debugging_route_to_each_reference(self):
        for name, folder in [("swift", REFS / "swift"), ("debugging", REFS)]:
            entry = (MODULES / f"{name}.md").read_text()
            with self.subTest(name=name):
                self.assertLess(len(entry.split()), 350)
                files = re.findall(r"`(\.\./references/[\w/-]+\.md)`", entry)
                resolved = [(MODULES / rel).resolve() for rel in files]
                self.assertTrue(resolved)
                self.assertCountEqual(resolved, folder.glob("*.md"))
                for ref in resolved:
                    self.assertIn("THIRD_PARTY.md", ref.read_text().splitlines()[-1])

    @unittest.skipUnless(shutil.which("swiftc"), "needs the Swift compiler")
    def test_public_sendable(self):
        text = (REFS / "swift/concurrency.md").read_text()
        snippet, = re.findall(r"```swift\n(.*?)```", text, re.S)
        with tempfile.TemporaryDirectory() as folder:
            src = Path(folder) / "Reading.swift"
            for code, ok in [(snippet, True), (snippet.replace("@frozen ", ""), False),
                             (snippet.replace("@frozen ", "").replace("Reading {", "Reading: Sendable {"), True)]:
                src.write_text(code)
                p = subprocess.run(["swiftc", "-swift-version", "6", "-strict-concurrency=complete",
                                    "-typecheck", str(src)], cwd=folder, capture_output=True, text=True)
                self.assertEqual(p.returncode == 0, ok, p.stderr)
                if not ok:
                    self.assertIn("Sendable", p.stderr)
