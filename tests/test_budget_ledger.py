"""The shipped CLI must survive retries, including concurrent writers."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/games/guides/game-autoresearch/scripts/budget_ledger.py"


class Ledger(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.ledger = Path(temp.name) / "ledger.json"
        self.call("init", "--project", "local", "--max-usd", "10", "--max-wall-hours", "8")

    def call(self, *args, ok=True):
        p = subprocess.run([sys.executable, "-B", str(SCRIPT), "--ledger", str(self.ledger), *args],
                           capture_output=True, text=True, timeout=12)
        self.assertEqual(p.returncode == 0, ok, p.stdout + p.stderr)
        return json.loads(p.stdout if ok else p.stderr)

    def job(self, verb, job="one", usd="6", **kwargs):
        return self.call(verb, "--job", job, "--usd", usd, "--hours", "1", **kwargs)

    def test_settlement_is_idempotent_and_changes_require_reconciliation(self):
        self.job("hold")
        result = self.job("settle")
        original = self.ledger.read_bytes()
        self.assertEqual(self.job("settle"), result)
        self.assertEqual(self.job("settle", usd="7", ok=False)["error"], "settlement_conflict")
        self.job("hold", usd="1", ok=False)
        self.assertEqual(self.ledger.read_bytes(), original)
        self.assertEqual(len(json.loads(original)["entries"]), 1)
        self.assertEqual(result["spent_usd"], 6)
        self.assertEqual(result["held_usd"], 0)

    def test_hold_retry_and_conflict(self):
        first = self.job("hold")
        self.assertEqual(self.job("hold"), first)
        self.job("hold", usd="2", ok=False)
        self.job("hold", "two", "5", ok=False)
        self.assertEqual(self.call("status")["allocatable_usd"], 4)

    def test_writers_preserve_distinct_jobs_and_retries_count_once(self):
        def close(job):
            return self.job("settle", job, "1")
        with ThreadPoolExecutor(max_workers=5) as pool:
            list(pool.map(close, ["a", "b", "c", "a", "a", "b", "d", "e"]))
        self.assertCountEqual([e["job"] for e in json.loads(self.ledger.read_bytes())["entries"]], list("abcde"))
        self.assertEqual(self.call("status")["spent_usd"], 5)

    def test_scaffold_keeps_delegation_optional(self):
        project = self.ledger.parent / "demo"
        subprocess.run([sys.executable, "-B", str(SCRIPT.with_name("init_autoresearch_project.py")),
                        "--name", "demo", "--dir", str(project), "--mode", "byog",
                        "--loop-mode", "git-ratchet"], check=True, capture_output=True)
        text = "\n".join(p.read_text() for p in project.glob("*.md"))
        self.assertIn("unless the user requests delegation", text)
        self.assertNotIn("spawn a parallel subagent", text.lower())
        self.assertNotIn("git reset --hard", text)
