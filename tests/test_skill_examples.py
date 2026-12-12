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

    @unittest.skipUnless(shutil.which("tsc") and shutil.which("node"), "needs TypeScript and Node")
    def test_typescript_examples(self):
        text = (MODULES / "typescript-patterns.md").read_text()
        snippets = re.findall(r"```ts\n(.*?)```", text, re.S)
        with tempfile.TemporaryDirectory() as folder:
            src = Path(folder) / "examples.ts"
            src.write_text("\n".join(snippets) + """
const dark: "dark" = defaults.theme;
// @ts-expect-error a ready result must carry its rows
const invalid: ResultState = { kind: "ready" };
const start = new Date(1000);
const interval = makeTimeRange(start, 25);
start.setTime(0);
if (interval.startMs !== 1000 || interval.endMs !== 1025) throw Error("mutable range");
if (makeTimeRange(start, 0).endMs !== 0) throw Error("invalid zero");
for (const bad of [-1, NaN, Infinity, "1", 0.5, Number.MAX_SAFE_INTEGER]) {
  let rejected = false;
  try { makeTimeRange(start, bad); } catch (error) { rejected = error instanceof RangeError; }
  if (!rejected) throw Error("accepted " + String(bad));
}
if (isAgentId("other") || !isAgentId("agent_0")) throw Error("bad guard");
""")
            subprocess.run(["tsc", "--strict", "--noUncheckedIndexedAccess", "--target", "es2022",
                            "--typeRoots", "empty", str(src)], cwd=folder, check=True)
            subprocess.run(["node", "examples.js"], cwd=folder, check=True)
