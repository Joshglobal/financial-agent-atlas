"""Small offline regression suite. Run with python3 -m unittest."""

import json
import unittest

import build


class CatalogTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((build.ROOT / "atlas.json").read_text(encoding="utf-8"))
        self.first = self.data["tools"][0]

    def test_directory_has_one_heading_per_project(self):
        build.validate(self.data)
        text = build.directory(self.data)
        self.assertEqual(text.count("\n### ["), len(self.data["tools"]))
        for tool in self.data["tools"]:
            self.assertIn(f"]({tool['url']})", text)
            self.assertIn(build.markdown(tool["question"]), text)

    def test_no_unknown_fields(self):
        self.first["draft"] = "unpublished"
        with self.assertRaises(ValueError):
            build.validate(self.data)

    def test_reject_duplicates(self):
        self.data["tools"].append(dict(self.first))
        with self.assertRaises(ValueError):
            build.validate(self.data)

    def test_invalid_sources(self):
        for url in ("javascript:void(0)", "file:///example", "https://localhost", "http://example.org"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                self.first["url"] = url
                build.validate(self.data)

    def test_reject_post_tracking(self):
        self.first["via"] = "https://x.com/example/status/123?tracking=123"
        with self.assertRaises(ValueError):
            build.validate(self.data)

    def test_featured_project_must_exist(self):
        self.data["featured"][0] = "unknown-project"
        with self.assertRaises(ValueError):
            build.validate(self.data)

    def test_reject_future_record(self):
        self.first["updated"] = "9999-12-31"
        with self.assertRaises(ValueError):
            build.validate(self.data)

    def test_escape_markdown(self):
        self.assertEqual(build.markdown("<b>text</b>"), "&lt;b&gt;text&lt;/b&gt;")
        self.assertNotIn("[x]", build.markdown("[x](example)"))


if __name__ == "__main__":
    unittest.main()
