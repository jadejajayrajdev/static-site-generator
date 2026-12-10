import unittest

from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD_TEXT)
        node2 = TextNode("This is a text node", TextType.BOLD_TEXT)
        self.assertEqual(node, node2)

    def test_eq_with_url(self):
        node = TextNode("wikipedia", TextType.LINK, "https://www.wikipedia.org/")
        node2 = TextNode("wikipedia", TextType.LINK, "https://www.wikipedia.org/")
        self.assertEqual(node, node2)

    def test_text_not_eq(self):
        node = TextNode("This is a text node", TextType.ITALIC_TEXT)
        node2 = TextNode("This is another text node", TextType.ITALIC_TEXT)
        self.assertNotEqual(node, node2)

    def test_type_not_eq(self):
        node = TextNode("This is a text node", TextType.BOLD_TEXT)
        node2 = TextNode("This is a text node", TextType.TEXT)
        self.assertNotEqual(node, node2)

    def test_url_not_eq(self):
        node = TextNode("wikipedia", TextType.LINK, "https://www.wikipedia.org/")
        node2 = TextNode("wikipedia", TextType.LINK, "https://www.wikipedia.com/")
        self.assertNotEqual(node, node2)

    def test_url_not_provided(self):
        node = TextNode("wikipedia", TextType.LINK, "https://www.wikipedia.org/")
        node2 = TextNode("wikipedia", TextType.LINK)
        self.assertNotEqual(node, node2)

if __name__ == "__main__":
    unittest.main()
