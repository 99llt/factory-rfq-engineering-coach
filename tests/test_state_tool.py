from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = (
    PROJECT_ROOT
    / "skill"
    / "factory-rfq-engineering-coach"
    / "scripts"
    / "state_tool.py"
)


class StateToolTests(unittest.TestCase):
    def run_tool(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            check=False,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )

    def test_init_record_and_show(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            state_path = Path(directory) / "learner.json"

            initialized = self.run_tool("init", "--state", str(state_path), "--learner", "portfolio")
            self.assertEqual(initialized.returncode, 0, initialized.stderr)

            recorded = self.run_tool(
                "record",
                "--state",
                str(state_path),
                "--learner",
                "portfolio",
                "--module",
                "evidence",
                "--status",
                "in-progress",
                "--score",
                "3",
                "--note",
                "Preserved drawing coordinates and customer wording",
            )
            self.assertEqual(recorded.returncode, 0, recorded.stderr)

            shown = self.run_tool("show", "--state", str(state_path))
            self.assertEqual(shown.returncode, 0, shown.stderr)
            state = json.loads(shown.stdout)
            self.assertEqual(state["current_focus"], "evidence")
            self.assertEqual(state["capabilities"]["evidence"]["score"], 3)
            self.assertEqual(state["modules"]["evidence"]["status"], "in-progress")
            self.assertEqual(len(state["session_log"]), 1)

    def test_record_creates_missing_state(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            state_path = Path(directory) / "new.json"
            result = self.run_tool(
                "record",
                "--state",
                str(state_path),
                "--module",
                "operations",
                "--status",
                "complete",
                "--score",
                "4",
                "--note",
                "Defined idempotency and a prebuilt kill switch",
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue(state_path.exists())

    def test_invalid_score_does_not_create_state(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            state_path = Path(directory) / "invalid.json"
            result = self.run_tool(
                "record",
                "--state",
                str(state_path),
                "--module",
                "evaluation",
                "--status",
                "in-progress",
                "--score",
                "9",
                "--note",
                "invalid",
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(state_path.exists())


if __name__ == "__main__":
    unittest.main()

