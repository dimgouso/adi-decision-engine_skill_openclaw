from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "adi-decision-engine"
SCRIPTS = BUNDLE / "scripts"
EXAMPLES = BUNDLE / "examples"


def run_command(*args: str, input_text: str | None = None) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, *args],
        input=input_text,
        text=True,
        capture_output=True,
        check=False,
        cwd=ROOT,
    )


class BundleSmokeTests(unittest.TestCase):
    def test_validate_vendor_selection(self) -> None:
        result = run_command(
            str(SCRIPTS / "validate_request.py"),
            "--input",
            str(EXAMPLES / "vendor_selection.json"),
        )
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn("valid DecisionRequest", result.stdout)

    def test_run_route_planning(self) -> None:
        result = run_command(
            str(SCRIPTS / "run_adi.py"),
            "--input",
            str(EXAMPLES / "route_planning.json"),
        )
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertIn("best_option", payload)
        self.assertIn("ranking", payload)
        self.assertEqual(payload["policy_applied"], "balanced")

    def test_normalize_freeform_brief(self) -> None:
        brief = "\n".join(
            [
                "Choose a route to the airport while balancing time and walking.",
                "- Metro + Walk",
                "- Direct Bus",
                "- Ride Hail",
            ]
        )
        result = run_command(
            str(SCRIPTS / "normalize_problem.py"),
            "--input",
            "-",
            input_text=brief,
        )
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertFalse(payload["ready_to_run"])
        self.assertGreaterEqual(len(payload["request"]["options"]), 3)
        self.assertIn("criteria", payload["missing_fields"])


if __name__ == "__main__":
    unittest.main()
