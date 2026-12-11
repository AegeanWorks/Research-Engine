"""Every directory under projects/ is named in the project scan.

The scan documents the AIKit workspace (projects/), so this test only has
meaning inside that layout: this repo checked out as
``<workspace>/projects/research-engine``. Point ``AIKIT_PROJECTS_DIR`` at a
workspace ``projects/`` directory to run it from anywhere else. Outside the
AIKit workspace layout (a standalone Research-Engine clone) the test skips
instead of failing on whatever siblings the clone happens to have.
"""

from __future__ import annotations

import os
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCAN = ROOT / "docs" / "merge" / "PROJECTS-SCAN.md"


def projects_dir() -> Path:
    override = os.environ.get("AIKIT_PROJECTS_DIR")
    if override:
        return Path(override)
    return ROOT.parent


class ProjectsScanCoverageTests(unittest.TestCase):
    def test_every_top_level_and_archived_project_is_listed(self) -> None:
        projects = projects_dir()
        if not (projects / "research-engine").is_dir():
            self.skipTest(
                "AIKit workspace layout not present (no research-engine sibling "
                f"under {projects}); set AIKIT_PROJECTS_DIR to run this check")
        text = SCAN.read_text(encoding="utf-8")
        expected = {
            path.name
            for path in projects.iterdir()
            if path.is_dir()
            and not path.name.startswith(".")
            and "baseline" not in path.name.lower()
        }
        archive_dir = projects / "archive"
        archived = (
            {
                f"archive/{path.name}"
                for path in archive_dir.iterdir()
                if path.is_dir() and "baseline" not in path.name.lower()
            }
            if archive_dir.is_dir()
            else set()
        )
        missing = sorted(
            name for name in expected | archived
            if f"`{name}`" not in text
        )
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()
