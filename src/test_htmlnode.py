import unittest
from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        html_node = HTMLNode(tag="div", value="Hello", children=[], props={"class": "my-class"})
        self.assertEqual(html_node.props_to_html(), "class=\"my-class\"")
        self.assertEqual(html_node.__repr__(), "HTMLNode(tag=div, value=Hello, children=[], props={'class': 'my-class'})")
        html_node2 = HTMLNode(tag="div", value="Hello", children=[], props={"class": "not-my-class"})
        self.assertNotEqual(html_node.__repr__(), html_node2.__repr__())


if __name__ == "__main__":
    unittest.main()