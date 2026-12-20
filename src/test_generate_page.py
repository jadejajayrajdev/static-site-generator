import unittest

from generate_page import extract_title


class TestGeneratePage(unittest.TestCase):
    def test_extract_title(self):
        md = "# This is a title"
        title = extract_title(md)
        self.assertEqual(title, "This is a title")

    def test_extract_title_2(self):
        md = "## This is a title"
        self.assertRaises(Exception, extract_title, md)

    def test_extract_title_3(self):
        md = """
# This is a title

This is some description about the topic.
The description continues!
"""
        title = extract_title(md)
        self.assertEqual(title, "This is a title")

if __name__ == "__main__":
    unittest.main()
