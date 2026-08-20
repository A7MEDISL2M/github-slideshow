"""Basic structural tests for the Jekyll slideshow.

These validate the invariants the site relies on: posts must carry valid
YAML front matter, referenced layouts must exist, and the reveal.js assets
referenced by the templates must be present in node_modules.

Run with: python3 -m unittest discover -s test -v
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FRONT_MATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)


def parse_front_matter(path):
    """Return the front matter of a Jekyll file as a dict, or None if absent."""
    text = path.read_text(encoding="utf-8")
    match = FRONT_MATTER_RE.match(text)
    if not match:
        return None
    data = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            data[key.strip()] = value.strip().strip('"\'')
    return data


class SlideshowStructureTest(unittest.TestCase):
    def test_config_defines_a_title(self):
        config = (ROOT / "_config.yml").read_text(encoding="utf-8")
        title_line = re.search(r"^title\s*:\s*(\S+)", config, re.MULTILINE)
        self.assertIsNotNone(title_line, "_config.yml must define a site title")

    def test_posts_have_valid_front_matter(self):
        posts = sorted((ROOT / "_posts").glob("*.md"))
        self.assertTrue(posts, "expected at least one slide in _posts/")
        for post in posts:
            with self.subTest(post=post.name):
                front_matter = parse_front_matter(post)
                self.assertIsNotNone(
                    front_matter, f"{post.name} is missing YAML front matter"
                )
                self.assertIn(
                    "layout", front_matter, f"{post.name} must declare a layout"
                )
                layout_path = ROOT / "_layouts" / (front_matter["layout"] + ".html")
                self.assertTrue(
                    layout_path.exists(),
                    f"{post.name} references missing layout "
                    f"'{front_matter['layout']}'",
                )
                self.assertIn(
                    "title", front_matter, f"{post.name} must declare a title"
                )

    def test_index_layout_reference_is_valid(self):
        front_matter = parse_front_matter(ROOT / "index.html")
        self.assertIsNotNone(front_matter, "index.html is missing front matter")
        layout_path = ROOT / "_layouts" / (front_matter["layout"] + ".html")
        self.assertTrue(
            layout_path.exists(),
            f"index.html references missing layout '{front_matter['layout']}'",
        )

    def test_reveal_assets_referenced_by_head_exist(self):
        head = (ROOT / "_includes" / "head.html").read_text(encoding="utf-8")
        hrefs = re.findall(r'(?:href|src)\s*=\s*["\']([^"\']+)["\']', head)
        paths = [h for h in hrefs if "node_modules" in h]
        self.assertTrue(paths, "head.html should reference reveal.js assets")
        for href in paths:
            # Strip liquid tags like {{ site.baseurl }} from the path
            clean = re.sub(r"\{\{[^}]*\}\}", "", href).lstrip("/")
            with self.subTest(asset=href):
                self.assertTrue(
                    (ROOT / clean).exists(),
                    f"referenced asset missing on disk: {href}",
                )


if __name__ == "__main__":
    unittest.main()
