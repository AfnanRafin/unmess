import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "unmess"


class PackageTest(unittest.TestCase):
    def test_entry_points_agree_on_the_skill_name(self):
        plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        marketplace = json.loads(
            (ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8")
        )
        entry, = marketplace["plugins"]
        self.assertEqual(entry["name"], SKILL.name)
        self.assertEqual(plugin["name"], SKILL.name)
        self.assertEqual((ROOT / entry["source"]).resolve(), ROOT)
        frontmatter = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[1]
        self.assertIn(f"name: {SKILL.name}", frontmatter.splitlines())
        self.assertRegex(frontmatter, r"(?m)^description: \S")

    def test_local_markdown_links_resolve(self):
        for path in ROOT.rglob("*.md"):
            if ".dist" in path.parts:
                continue
            contents = path.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(([^)]+)\)", contents):
                if "://" in target or target.startswith("#"):
                    continue
                with self.subTest(file=path.relative_to(ROOT), link=target):
                    self.assertTrue((path.parent / target.split("#")[0]).exists())
