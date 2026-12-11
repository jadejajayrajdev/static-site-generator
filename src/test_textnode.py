import unittest

from textnode import TextNode, TextType, text_node_to_html_node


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

    def test_text_to_html(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_bold_text_to_html(self):
        node = TextNode("This is a bold text node", TextType.BOLD_TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is a bold text node")

    def test_italic_text_to_html(self):
        node = TextNode("This is a italic text node", TextType.ITALIC_TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is a italic text node")

    def test_code_text_to_html(self):
        node = TextNode("This is code text node", TextType.CODE_TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "This is code text node")

    def test_link_to_html(self):
        node = TextNode("This is a link", TextType.LINK, "https://www.wikipedia.org/")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "This is a link")
        self.assertEqual(html_node.props, {"href": "https://www.wikipedia.org/"})

    def test_link_to_html_without_url(self):
        node = TextNode("This is a link", TextType.LINK)
        self.assertRaises(ValueError, text_node_to_html_node, node)

    def test_img_to_html(self):
       node = TextNode("Description of image", TextType.IMAGE, "url/of/image.jpg")
       html_node = text_node_to_html_node(node)
       self.assertEqual(html_node.tag, "img")
       self.assertEqual(html_node.value, "")
       self.assertEqual(html_node.props, {"src": "url/of/image.jpg", "alt": "Description of image"})

    def test_img_to_html_wthout_link(self):
        node = TextNode("Description of image", TextType.IMAGE)
        self.assertRaises(ValueError, text_node_to_html_node, node)

    def test_img_to_html_without_alt(self):
        node = TextNode("", TextType.IMAGE, "url/of/image.jpg")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props, {"src": "url/of/image.jpg", "alt": ""})

    def test_text_to_html_with_wrong_texttype(self):
        self.assertRaises(TypeError, TextNode, ("This is normal text node", "Wrong type"))


if __name__ == "__main__":
    unittest.main()
