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

    def use_reference_codes(self, with_column=True):
        codes = {"shots/007": "1234567890", "motion/007": "4567890123", "apps/abc": "2456789012"}
        entries = {code: f"guides/references/{code}/DESIGN.md" for code in codes.values()}
        index = {
            "apps": {},
            "entries": entries,
            "legacy_entries": {key: entries[code] for key, code in codes.items()},
        }
        (self.root / "guides/index.json").write_text(json.dumps(index), encoding="utf-8")
        if with_column:
            with self.inventory.open(encoding="utf-8") as stream:
                header, *rows = csv.reader(stream)
            rows.append(["apps", "abc", "Studio", "Studio", "", "A soft fade", ""])
            with self.inventory.open("w", newline="", encoding="utf-8") as stream:
                writer = csv.writer(stream)
                writer.writerow(["reference_code", *header])
                for row in rows:
                    writer.writerow([codes.get(f"{row[0]}/{row[1]}", ""), *row])

    def test_current_catalog_resolves_tags_code_and_legacy_id(self):
        self.use_reference_codes()
        item, = self.lookup("swipe")
        self.assertEqual(item["reference_code"], "1234567890")
        self.assertEqual(item["id"], "shots/007")
        self.assertTrue(item["guide"].endswith("/guides/references/1234567890/DESIGN.md"))
        self.assertEqual(self.lookup("--code", "1234567890"), [item])
        self.assertEqual(self.lookup("--id", "shots/007"), [item])
        self.assertEqual(self.lookup("--id", "motion/007")[0]["reference_code"], "4567890123")

    def test_compatibility_map_with_older_inventory(self):
        self.use_reference_codes(with_column=False)
        item, = self.lookup("--id", "motion/007")
        self.assertEqual(item["reference_code"], "4567890123")
        self.assertEqual(self.lookup("--code", "4567890123"), [item])

    def test_app_profile_only_for_direct_lookup(self):
        self.use_reference_codes()
        profile, = self.lookup("--code", "2456789012")
        self.assertIsNone(profile["recording"])
        self.assertEqual([x["id"] for x in self.lookup("--app", "Studio")], ["motion/007"])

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
