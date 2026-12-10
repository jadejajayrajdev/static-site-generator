import unittest

from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_prop_to_html(self):
        node = HTMLNode(props={
            "href": "https://www.google.com",
            "target": "_blank",
        })
        expected = ' href="https://www.google.com" target="_blank"'
        self.assertEqual(expected, node.props_to_html())

    def test_prop_to_html_2(self):
        node = HTMLNode()
        expected = ""
        self.assertEqual(expected, node.props_to_html())

    def test_prop_to_html_3(self):
        node = HTMLNode(props={
            "href": "https://www.google.com",
            "target": "_blank",
        })
        expected = ' href=https://www.google.com target=_blank'
        self.assertNotEqual(expected, node.props_to_html())

    def test_prop_to_html_4(self):
        node = HTMLNode(props={
            "href": "https://www.google.com",
            "target": "_blank",
        })
        expected = "href=https://www.google.com target=_blank"
        self.assertNotEqual(expected, node.props_to_html())

    def test_repr(self):
        node = HTMLNode(
            "p",
            "What a strange world",
            None,
            {"class": "primary"},
        )
        self.assertEqual(
            node.__repr__(),
            "HTMLNode(tag: p, value: What a strange world, children: None, properties: {'class': 'primary'})",
        )

if __name__ == "__main__":
    unittest.main()
