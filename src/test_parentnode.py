import unittest

from parentnode import ParentNode
from src.leafnode import LeafNode


class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span><b>grandchild</b></span></div>")

    def test_to_html_with_multiple_children(self):
        child_node = LeafNode("span", "child")
        child_node2 = LeafNode(None, "child2")
        child_node3 = LeafNode("b", "child3")
        parent_node = ParentNode("div", [child_node, child_node2, child_node3])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span>child2<b>child3</b></div>")

    def test_to_html_with_multiple_parent_children(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        grandchild_node2 = LeafNode("b", "grandchild2")
        child_node2 = ParentNode("span", [grandchild_node2])
        parent_node = ParentNode("div", [child_node, child_node2])
        self.assertEqual(parent_node.to_html(), "<div><span><b>grandchild</b></span><span><b>grandchild2</b></span></div>")

    def test_to_html_with_no_children(self):
        parent_node = ParentNode("div", [])
        self.assertRaises(ValueError, parent_node.to_html)

    def test_to_html_with_no_tag(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("", [child_node])
        self.assertRaises(ValueError, parent_node.to_html)

    def test_to_html_with_props(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node], {"backgroundcolor": "black", "font-color": "white"})
        self.assertEqual(parent_node.to_html(), '<div backgroundcolor="black" font-color="white"><span>child</span></div>')

    def test_to_html_with_children_with_props(self):
        child_node = LeafNode("span", "child", {"backgroundcolor": "black", "font-color": "white"})
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), '<div><span backgroundcolor="black" font-color="white">child</span></div>')

    def test_repr(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode(
            "p",
            [child_node],
            {"class": "primary"},
        )
        self.assertEqual(
            parent_node.__repr__(),
            "ParentNode(tag: p, children: [LeafNode(tag: span, value: child, properties: None)], properties: {'class': 'primary'})",
        )

if __name__ == "__main__":
    unittest.main()
