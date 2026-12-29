"""Exercise the actual installer with isolated homes and no network."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
START = b"<!-- mstack:start -->"
END = b"<!-- mstack:end -->"
PACKS = "mstack plan architect security design motion learn ml games".split()


class Installer(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="mstack home ")
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.bin = self.home / "bin"
        self.bin.mkdir()
        self.env = {"HOME": str(self.home), "PATH": f"{self.bin}:/usr/bin:/bin"}
        self.stub("git", 'echo git >> "$HOME/calls"; exit "${GIT_RESULT:-0}"')
        self.stub("codex", 'exit "${HOST_RESULT:-0}"')
        self.stub("opencode", "exit 0")
        self.cursor = self.home / ".cursor/skills"
        self.cursor.mkdir(parents=True)
        self.agents = self.home / ".codex/AGENTS.md"
        self.agents.parent.mkdir()
        self.clone = self.home / ".mstack"
        (self.clone / ".git").mkdir(parents=True)
        for pack in PACKS:
            dest = self.clone / "skills" / pack
            dest.mkdir(parents=True)
            (dest / "SKILL.md").write_text(f"---\nname: {pack}\ndescription: Sample\n---\n")
        self.rules = self.clone / "skills/mstack/RULES.md"
        self.rules.write_bytes(b"new\nrules\n")

    def stub(self, name, body):
        tool = self.bin / name
        tool.write_text("#!/bin/sh\n" + body + "\n")
        tool.chmod(0o700)

    def invoke(self, hosts, *args, ok=True, **env):
        cmd = ["bash", str(ROOT / "install.sh"), "--only", hosts, *args]
        p = subprocess.run(cmd, cwd=self.home, env={**self.env, **env}, stdin=subprocess.DEVNULL,
                           capture_output=True, text=True, timeout=12)
        self.assertEqual(p.returncode == 0, ok, p.stdout + p.stderr)
        return p.stdout + p.stderr

    def test_update_and_remove_preserve_external_bytes(self):
        for nl in (b"\n", b"\r\n"):
            prefix = nl.join([b"uno", "á".encode(), b"", b""])
            suffix = nl + b"dos\t  " + nl + nl + b"end"
            self.agents.write_bytes(prefix + nl.join([START, b"old", END, b""]) + suffix)
            self.agents.chmod(0o600)
            expected = prefix + nl.join([START, b"new", b"rules", END, b""]) + suffix
            for _ in range(2):
                self.invoke("codex")
                self.assertEqual(self.agents.read_bytes(), expected)
            self.assertEqual(self.agents.stat().st_mode & 0o777, 0o600)
            self.invoke("codex", "--uninstall")
            self.assertEqual(self.agents.read_bytes(), prefix + suffix)

    def test_droid_updates_an_existing_install(self):
        # Droid exits 1 when the marketplace or the plugin is already there.
        self.stub("droid", 'echo "$*" >> "$HOME/droid"; case "$*" in *" add "*|*" install "*) exit 1 ;; esac')
        rules = self.home / ".factory/AGENTS.md"
        rules.parent.mkdir()
        rules.write_bytes(b"mine\n" + START + b"\nold\n" + END + b"\n")
        self.invoke("droid")
        calls = (self.home / "droid").read_text().splitlines()
        self.assertIn("plugin marketplace update mstack", calls)
        self.assertEqual(calls[-1], "plugin update mstack@mstack")
        self.assertEqual(rules.read_bytes(), b"mine\n" + START + b"\nnew\nrules\n" + END + b"\n")

    def test_round_trip_without_existing_block(self):
        for original in (b"one\n\n", b"one", b"one\r\n\r\n"):
            self.agents.write_bytes(original)
            self.invoke("codex")
            self.assertEqual(self.agents.read_bytes().count(START), 1)
            self.invoke("codex", "--uninstall")
            self.assertEqual(self.agents.read_bytes(), original)

    def test_ambiguous_rules_are_never_replaced(self):
        for marks in ((START,), (END,), (END, START), (START, START, END), (START, END, START, END)):
            original = b"\n".join((b"one", *marks, b"two"))
            self.agents.write_bytes(original)
            for opts in ((), ("--uninstall",)):
                self.invoke("codex", *opts, ok=False)
                self.assertEqual(self.agents.read_bytes(), original)

    def test_clone_failure_does_not_succeed_for_next_host(self):
        out = self.invoke("cursor,opencode", ok=False, GIT_RESULT="47")
        self.assertNotIn("installed in:", out)
        self.assertFalse((self.home / ".config/opencode/AGENTS.md").exists())
        self.assertEqual(list(self.cursor.iterdir()), [])

    def test_unsupported_encoding_never_truncates_instructions(self):
        original = "preserve this line\n".encode("utf-16")
        self.agents.write_bytes(original)
        for opts in ((), ("--uninstall",)):
            self.invoke("codex", *opts, ok=False)
            self.assertEqual(self.agents.read_bytes(), original)

    def test_bad_sources_cannot_replace_existing_rules(self):
        self.agents.write_bytes(b"preserve\n")
        for text in (b"", b"   \n", b"new\x00rules\n"):
            self.rules.write_bytes(text)
            self.invoke("codex", ok=False)
            self.assertEqual(self.agents.read_bytes(), b"preserve\n")
        self.rules.unlink()
        self.invoke("codex", ok=False)
        self.assertEqual(self.agents.read_bytes(), b"preserve\n")

    def test_link_failure_and_missing_source(self):
        self.stub("ln", "exit 48")
        self.invoke("cursor", ok=False)
        (self.bin / "ln").unlink()
        (self.clone / "skills/design/SKILL.md").unlink()
        self.invoke("cursor", ok=False)
        self.assertFalse((self.cursor / "design").is_symlink())

    def test_broken_foreign_link_is_reported_and_preserved(self):
        (self.cursor / "design").symlink_to("../other")
        self.assertIn("design", self.invoke("cursor", ok=False))
        self.assertEqual(os.readlink(self.cursor / "design"), "../other")
        self.invoke("cursor", "--uninstall")
        self.assertEqual(os.readlink(self.cursor / "design"), "../other")

    def test_failed_uninstall_is_not_success(self):
        for tool in ("claude", "codex", "droid", "gemini", "agy"):
            self.stub(tool, "exit 47")
            self.invoke("antigravity" if tool == "agy" else tool, "--uninstall", ok=False)

    def test_check_only_reads(self):
        self.invoke("cursor,opencode")
        calls = (self.home / "calls").read_bytes()
        self.invoke("cursor,opencode", "--check")
        (self.cursor / "design").unlink()
        out = self.invoke("cursor", "--check", ok=False)
        self.assertIn("design", out)
        self.assertFalse((self.cursor / "design").is_symlink())
        self.assertEqual((self.home / "calls").read_bytes(), calls)

    def test_symlinked_instructions_are_not_replaced(self):
        other = self.home / "other"
        other.write_text("shared\n")
        self.agents.symlink_to(other)
        self.invoke("codex", ok=False)
        self.assertTrue(self.agents.is_symlink())
        self.assertEqual(other.read_text(), "shared\n")
