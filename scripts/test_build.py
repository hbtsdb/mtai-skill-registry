import json
import os
import tempfile
import unittest
from pathlib import Path

from build import build


class CatalogOrder(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(temp.name)

    def skill(self, slug, extra=""):
        folder = Path("skills") / slug
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "SKILL.md").write_text(
            f"---\nid: {slug}\npublished: true\nname: Example\nversion: '1'\n"
            f"description: Example\ncategory: Test\nauthor: Test\nlicense: MIT\n{extra}\n---\nBody",
            encoding="utf-8",
        )

    def test_featured_then_descending_priority_then_slug(self):
        self.skill("a")
        self.skill("b", "sort: 0")
        self.skill("c", "sort: 300")
        self.skill("d", "featured: true")
        self.skill("e", "featured: true\nsort: 100")
        self.skill("f", "sort: -1")
        build()
        items = json.loads(Path("dist/skills.json").read_text(encoding="utf-8"))
        self.assertEqual([item["id"] for item in items], ["e", "d", "c", "a", "b", "f"])

    def test_invalid_priority(self):
        for value in ("true", "'100'", "1.5", "null"):
            with self.subTest(value=value):
                self.skill("a", f"sort: {value}")
                with self.assertRaisesRegex(ValueError, "sort must be an integer"):
                    build()


if __name__ == "__main__":
    unittest.main()
