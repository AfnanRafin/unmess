import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "skills/unmess/scripts/inventory.py"


class InventoryTest(unittest.TestCase):
    def test_orders_sources_and_ignores_hidden_and_dependency_files(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "node_modules").mkdir()
            (root / ".venv").mkdir()
            for name in ("b.py", "a.ts", ".local.py", ".venv/site.py", "node_modules/lib.js"):
                (root / name).write_bytes(b"x" * 10)
            (root / "main.py").write_bytes(b"x" * 20)
            result = subprocess.check_output(
                [sys.executable, str(SCRIPT), directory, "--limit", "2"], text=True
            )
            self.assertEqual(json.loads(result), {
                "source_files": 3,
                "largest": [{"path": "main.py", "bytes": 20}, {"path": "a.ts", "bytes": 10}],
            })

    def test_rejects_invalid_limit(self):
        with TemporaryDirectory() as directory:
            result = subprocess.run(
                [sys.executable, str(SCRIPT), directory, "--limit", "0"],
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("--limit must be positive", result.stderr)
