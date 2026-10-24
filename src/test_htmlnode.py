import unittest
from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        node = HTMLNode(tag = "h1", value = "This is a header", 
                        children = None, props = {"h1": "This is a header", 
                                                  "p": "This is a test"})
        node2 = HTMLNode(tag = "h1", value = "This is a header", 
                        children = None, props = {"h1": "This is a header", 
                                                  "p": "This is a test"})
        self.assertEqual(node, node2)

    def test_noteq_props(self):
        node = HTMLNode(tag = "h1", value = "This is a header", 
                        children = None, props = {"h2": "This is a header", 
                                                  "p": "This is a test"})
        node2 = HTMLNode(tag = "h1", value = "This is a header", 
                        children = None, props = {"h1": "This is a header", 
                                                  "p": "This is a test"})
        node3 = HTMLNode(tag = "h1", value = "This is a header", 
                        children = None, props = {"h1": "This is a header", 
                                                  "p": "This is not a test"})
        self.assertNotEqual(node, node2)
        self.assertNotEqual(node, node3)

    def test_noteq_node(self):
        node = HTMLNode(tag = "h1", value = "This is a header", 
                        children = None, props = {"h2": "This is a header", 
                                                  "p": "This is a test"})
        node2 = HTMLNode(tag = "h2", value = "This is a header", 
                        children = None, props = {"h1": "This is a header", 
                                                  "p": "This is a test"})
        node3 = HTMLNode(tag = "h1", value = "This is not a header", 
                        children = None, props = {"h1": "This is a header", 
                                                  "p": "This is not a test"})
        self.assertNotEqual(node, node2)
        self.assertNotEqual(node, node3)