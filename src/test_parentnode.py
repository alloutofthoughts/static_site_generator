import unittest
from htmlnode import ParentNode, LeafNode

class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_multiple_children(self):
        child_node = LeafNode("span", "child")
        child2_node = LeafNode("p", "child2")
        parent_node = ParentNode("div", [child_node, child2_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span><p>child2</p></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_no_children(self):
            parent_node = ParentNode("div", None)
            with self.assertRaises(ValueError):
                        parent_node.to_html()

    def test_to_html_no_tag(self):
            child_node = LeafNode("span", "child")
            parent_node = ParentNode(None, [child_node])
            with self.assertRaises(ValueError):
                        parent_node.to_html()

    def test_to_html_with_nesting(self):
        grandchild_node = LeafNode("b", "grandchild")
        more_child_node = ParentNode("p", [grandchild_node])
        child_node = ParentNode("span", [more_child_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><p><b>grandchild</b></p></span></div>",
        )