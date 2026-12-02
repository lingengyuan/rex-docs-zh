import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import sync


class TestSyncHelpers(unittest.TestCase):
    def test_insert_pages_groups_by_prefix(self):
        pages = [
            "installation",
            "customize/config",
            "customize/actions",
            "reference/cli",
        ]
        updated = sync.insert_pages(
            pages,
            ["customize/resume-rules", "features/session-restore", "reference/api"],
        )
        self.assertEqual(
            updated,
            [
                "installation",
                "customize/config",
                "customize/actions",
                "customize/resume-rules",
                "reference/cli",
                "reference/api",
                "features/session-restore",
            ],
        )

    def test_insert_pages_skips_duplicates(self):
        pages = ["installation", "customize/config"]
        updated = sync.insert_pages(pages, ["customize/config", "customize/actions"])
        self.assertEqual(updated, ["installation", "customize/config", "customize/actions"])

    def test_discover_linked_pages_filters_known(self):
        contents = [
            b"See https://www.superlogical.com/rex/docs/features/session-restore.md and "
            b"https://www.superlogical.com/rex/docs/customize/config.md and "
            b"https://www.superlogical.com/rex/docs/build/program-resume.md",
        ]
        found = sync.discover_linked_pages(contents, {"customize/config"})
        self.assertEqual(found, ["build/program-resume", "features/session-restore"])


if __name__ == "__main__":
    unittest.main()
