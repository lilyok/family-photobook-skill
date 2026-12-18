"""Offline tests using fictional dates and filenames."""

import io
import json
from pathlib import Path
import subprocess
import sys
import unittest


HELPER = Path(__file__).parent / "skills" / "family-photobook" / "timeline.py"
sys.path.insert(0, str(HELPER.parent))
from timeline import age, exact, interval, rank_photos


class TimelineTests(unittest.TestCase):
    def run_tool(self, story, birth):
        return subprocess.run(
            [sys.executable, str(HELPER), story, "--birth", birth],
            capture_output=True, text=True, check=False,
        )

    def test_month_straddles_birthday(self):
        data = json.loads(self.run_tool("2025-06", "2023-06-12").stdout)
        self.assertEqual(data["completed_months"], {"min": 23, "max": 24})

    def test_birth_month(self):
        data = json.loads(self.run_tool("2023-06", "2023-06-12").stdout)
        self.assertEqual(data["completed_months"], {"min": 0, "max": 0})

    def test_short_months(self):
        self.assertEqual(age(exact("2024-02-29"), exact("2025-02-28")), 12)
        self.assertEqual(age(exact("2025-01-31"), exact("2025-02-27")), 0)
        self.assertEqual(age(exact("2025-01-31"), exact("2025-02-28")), 1)

    def test_rejects_invalid_dates(self):
        for story in ("2022-01", "2025-02-29", "2025-13", "20250101"):
            self.assertNotEqual(self.run_tool(story, "2023-06-12").returncode, 0)

    def test_month_match_and_unknown_dates(self):
        stream = io.StringIO("file,date\na,2025-07-01\nb,2025-06-30\nc,\nd,2025-06-01\n")
        ranked, skipped = rank_photos(stream, *interval("2025-06"))
        self.assertEqual(skipped, 1)
        self.assertEqual([(r["file"], r["gap_days"]) for r in ranked],
                         [("b", 0), ("d", 0), ("a", 1)])

    def test_precise_day(self):
        stream = io.StringIO("date,file\n2025-06-11,a\n2025-06-12,b\n")
        photos, _ = rank_photos(stream, *interval("2025-06-12"))
        self.assertEqual([p["gap_days"] for p in photos], [0, 1])

    def test_bad_photo_date(self):
        with self.assertRaisesRegex(ValueError, "row 2"):
            rank_photos(io.StringIO("file,date\na,2025-06\n"), *interval("2025-06"))


if __name__ == "__main__":
    unittest.main()
