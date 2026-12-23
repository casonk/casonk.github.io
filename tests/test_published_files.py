"""Repository-internal files must stay out of the published site."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INTERNAL_DIRECTORIES = ("docs", "scripts", "tests")
LOCAL_ONLY = ("CHATHISTORY.md", "REFS-LOCAL.md")


def excluded_entries():
    config = (ROOT / "_config.yml").read_text(encoding="utf-8")
    block = re.search(r"^exclude:\n((?:  - .*\n)+)", config, re.MULTILINE).group(1)
    return {line[4:].strip().strip("\"'") for line in block.splitlines()}


class PublishedFilesTest(unittest.TestCase):
    def test_root_documents_are_excluded(self):
        documents = {path.name for path in ROOT.glob("*.md")} | set(LOCAL_ONLY)
        self.assertEqual(sorted(documents - excluded_entries()), [])

    def test_internal_directories_are_excluded(self):
        self.assertEqual(sorted(set(INTERNAL_DIRECTORIES) - excluded_entries()), [])


if __name__ == "__main__":
    unittest.main()
