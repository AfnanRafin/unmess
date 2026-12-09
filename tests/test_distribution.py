from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]


class DistributionTest(unittest.TestCase):
    def test_zip_contains_the_portable_skill_and_support_files(self):
        with TemporaryDirectory() as directory:
            output = Path(directory) / "skill.zip"
            subprocess.run(
                [sys.executable, str(ROOT / "scripts/package_skill.py"), "--output", str(output)],
                capture_output=True, check=True,
            )
            with ZipFile(output) as archive:
                self.assertIsNone(archive.testzip())
                self.assertEqual(set(archive.namelist()), {
                    "unmess/SKILL.md",
                    "unmess/LICENSE",
                    "unmess/agents/openai.yaml",
                    "unmess/references/refactoring.md",
                    "unmess/references/review-report.md",
                    "unmess/scripts/inventory.py",
                })
