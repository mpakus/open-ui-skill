"""Exercise the installed CLI contract against a small synthetic Open UI checkout."""

import csv
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/open-ui-animations/scripts/lookup.py"


class LookupTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / "guides").mkdir()
        (self.root / "library/index").mkdir(parents=True)
        index = {
            "apps": {"Test App": "guides/apps/test/DESIGN.md"},
            "entries": {
                "shots/007": "guides/shots/007/DESIGN.md",
                "shots/008": "guides/shots/008/DESIGN.md",
                "motion/007": "guides/motion/007/DESIGN.md",
            },
        }
        (self.root / "guides/index.json").write_text(json.dumps(index), encoding="utf-8")
        self.inventory = self.root / "library/index/inventory.csv"
        with self.inventory.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.writer(stream)
            writer.writerow(["section", "ID", "app", "title", "interaction", "description", "video"])
            writer.writerows([
                ["tags", "001", "Tags", "Swipe", "Swipe", "", ""],
                ["shots", "006", "Older", "Missing guide", "Swipe", "", "old.mp4"],
                ["shots", "007", "Test App", "Pick, then go", "Swipe, Bottom Sheet",
                 "Pull to close", "by-app/Test App/A+B.mp4"],
                ["shots", "008", "Test App", "Pager", "Swipe, Carousel", "", "page.mp4"],
                ["motion", "007", "Studio", "Color", "", "A soft fade", "fade.mp4"],
            ])

    def lookup(self, *args, error=False):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--root", str(self.root), *args],
            capture_output=True, text=True, timeout=5,
        )
        if error:
            self.assertEqual(result.returncode, 2)
            self.assertNotIn("Traceback", result.stderr)
            return result.stderr
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_intersects_whole_tags_and_encodes_media_path(self):
        item, = self.lookup("swipe", "BOTTOM SHEET", "--app", "test app")
        self.assertEqual(item["title"], "Pick, then go")
        self.assertTrue(item["guide"].endswith("/guides/shots/007/DESIGN.md"))
        self.assertTrue(item["app_guide"].endswith("/guides/apps/test/DESIGN.md"))
        self.assertTrue(item["recording"].endswith("/library/by-app/Test%20App/A%2BB.mp4"))
        self.assertEqual(self.lookup("sheet"), [])

    def test_preserves_section_and_leading_zeros(self):
        item, = self.lookup("--id", "motion/007")
        self.assertEqual(item["id"], "motion/007")
        self.assertIsNone(item["app_guide"])
        self.assertEqual(self.lookup("--id", "motion/7"), [])

    def test_ignores_non_records_and_limits_after_filtering(self):
        self.assertEqual([x["id"] for x in self.lookup("swipe")], ["shots/007", "shots/008"])
        self.assertEqual([x["id"] for x in self.lookup("swipe", "--limit", "1")], ["shots/007"])

    def test_text_finds_untagged_items(self):
        item, = self.lookup("--text", "SOFT fade")
        self.assertEqual(item["id"], "motion/007")
        self.assertEqual(self.lookup("--text", "pager", "--app", "Studio"), [])

    def test_invalid_input(self):
        self.assertIn("--limit", self.lookup("drag", "--limit", "0", error=True))
        self.assertIn("--app", self.lookup(error=True))

    def test_bad_metadata_is_distinct_from_no_matches(self):
        self.inventory.write_text("name,other\n", encoding="utf-8")
        self.assertIn("Missing inventory columns", self.lookup("tap", error=True))
        (self.root / "guides/index.json").write_text("{", encoding="utf-8")
        self.assertIn("metadata", self.lookup("tap", error=True))
