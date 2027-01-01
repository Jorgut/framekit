"""Exercise the production planner through its command-line interface."""

import json
from pathlib import Path
import subprocess
import sys
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "film_plan.py"


class FilmPlanTests(unittest.TestCase):
    def invoke(self, *args, expected=0):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), *args], capture_output=True, text=True
        )
        self.assertEqual(result.returncode, expected, result.stderr)
        if expected:
            self.assertEqual(result.stdout, "")
            self.assertIn("error:", result.stderr)
            return
        return json.loads(result.stdout)

    def test_deadlines_and_totals(self):
        for mode, milestones in [
            ("quick", [3, 13, 22, 30]),
            ("standard", [12, 54, 90, 120]),
            ("professional", [36, 162, 270, 360]),
            ("extended", [72, 324, 540, 720]),
        ]:
            with self.subTest(mode=mode):
                plan = self.invoke("--mode", mode)
                self.assertEqual(plan["mode"], mode)
                self.assertIsNone(plan["duration_seconds"])
                self.assertEqual(plan["budget_minutes"], milestones[-1])
                self.assertEqual(plan["remaining_minutes"], milestones[-1])
                self.assertEqual(plan["phases"][1]["name"], "full_preview")
                self.assertEqual([p["end_minute"] for p in plan["phases"]], milestones)
                total = 0
                for phase in plan["phases"]:
                    total += phase["minutes"]
                    self.assertEqual(total, phase["end_minute"])

    def test_extended_hours(self):
        for hours in (12, 17, 24):
            with self.subTest(hours=hours):
                plan = self.invoke("--mode", "extended", "--hours", str(hours))
                self.assertEqual(plan["budget_minutes"], 60 * hours)

    def test_elapsed_time_and_film_length_do_not_move_deadlines(self):
        for elapsed, remaining, action in [(29, 1, "continue"), (30, 0, "stop"), (31, 0, "stop")]:
            with self.subTest(elapsed=elapsed):
                plan = self.invoke("--mode", "quick", "--duration-seconds", "90",
                                   "--elapsed-minutes", str(elapsed))
                self.assertEqual(plan["duration_seconds"], 90)
                self.assertEqual(plan["elapsed_minutes"], elapsed)
                self.assertEqual(plan["remaining_minutes"], remaining)
                self.assertEqual(plan["action"], action)
                self.assertEqual(plan["phases"][1]["end_minute"], 13)

    def test_invalid_arguments(self):
        for args in [
            [], ["--mode", "unknown"], ["--mode", "standard", "--hours", "12"],
            ["--mode", "extended", "--hours", "11"],
            ["--mode", "extended", "--hours", "25"],
            ["--mode", "extended", "--hours", "12.5"],
            ["--mode", "quick", "--elapsed-minutes", "-1"],
            ["--mode", "quick", "--elapsed-minutes", "1.5"],
            ["--mode", "quick", "--duration-seconds", "0"],
            ["--mode", "quick", "--duration-seconds", "-1"],
        ]:
            with self.subTest(args=args):
                self.invoke(*args, expected=2)


if __name__ == "__main__":
    unittest.main()
