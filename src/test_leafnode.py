import unittest

from leafnode import LeafNode


class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), '<a href="https://www.google.com">Click me!</a>')

    def test_leaf_to_html_b(self):
        node = LeafNode("b", "I am Bob")
        self.assertEqual(node.to_html(), "<b>I am Bob</b>")

    def test_leaf_to_html_img(self):
        node = LeafNode("img", "", {"src": "url/of/image.jpg", "alt": "Description of image"})
        self.assertEqual(node.to_html(), '<img src="url/of/image.jpg" alt="Description of image" />')

    def test_repr(self):
        node = LeafNode(
            "p",
            "What a strange world",
            {"class": "primary"},
        )
        self.assertEqual(
            node.__repr__(),
            "LeafNode(tag: p, value: What a strange world, properties: {'class': 'primary'})",
        )

    def test_repr_2(self):
        node = LeafNode("img", "", {"src": "url/of/image.jpg", "alt": "Description of image"})
        self.assertEqual(node.__repr__(), "LeafNode(tag: img, value: , properties: {'src': 'url/of/image.jpg', 'alt': 'Description of image'})",)

if __name__ == "__main__":
    unittest.main()
