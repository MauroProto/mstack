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

    def test_training_check(self):
        text = (BASE.parent / "ml/modules/training-run.md").read_text(encoding="utf-8")
        snippet, = re.findall(r"```python\n(.*?)```", text, re.S)
        scope = {}
        exec(snippet, scope)
        check = scope["check"]
        noise = [0.05 if i % 2 else -0.05 for i in range(100)]
        falling = [3 * 0.98 ** i + 0.5 + noise[i] for i in range(100)]
        self.assertIsNone(check(falling))
        self.assertIsNone(check(falling[:-1] + [50.0]), "one finite spike is not a reason to stop")
        self.assertIsNone(check([2.0]), "too short to judge a trend")
        for bad in (float("nan"), float("inf")):
            self.assertEqual(check([bad])[0], "ERROR")
            self.assertEqual(check(falling + [bad])[0], "ERROR")
        self.assertEqual(check([1.0] * 50 + [2.0] * 50)[0], "ERROR")
        self.assertEqual(check([1.0] * 100)[0], "WARN")
