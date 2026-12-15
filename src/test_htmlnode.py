import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        html_node = HTMLNode(tag="div", value="Hello", children=[], props={"class": "my-class"})
        self.assertEqual(html_node.props_to_html(), "class=\"my-class\"")
        self.assertEqual(html_node.__repr__(), "HTMLNode(tag=div, value=Hello, children=[], props={'class': 'my-class'})")
        html_node2 = HTMLNode(tag="div", value="Hello", children=[], props={"class": "not-my-class"})
        self.assertNotEqual(html_node.__repr__(), html_node2.__repr__())

    def test_leaf_to_html_p(self):
        node = LeafNode(tag="p", value="Hello world")
        self.assertEqual(node.to_html(), "<p>Hello world</p>")
        node2 = LeafNode(tag="h2", value="Header", props={"class": "my-class"})
        self.assertEqual(node2.to_html(), "<h2 class=\"my-class\">Header</h2>")
        node3 = LeafNode(tag="span", value="Inline text", props={"style": "color: red;", "id": "my-span", "data-custom": "custom-value"})
        self.assertEqual(node3.to_html(), "<span style=\"color: red;\" id=\"my-span\" data-custom=\"custom-value\">Inline text</span>")

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_2_children(self):
        child1 = LeafNode("span", "child1")
        child2 = LeafNode("p", "child2")
        parent_node = ParentNode("div", [child1, child2])
        self.assertEqual(parent_node.to_html(), "<div><span>child1</span><p>child2</p></div>")

    def test_to_html_2_children_with_props(self):
        child1 = LeafNode("span", "child1", props={"class": "my-class"})
        child2 = LeafNode("p", "child2", props={"id": "my-id"})
        parent_node = ParentNode("div", [child1, child2])
        self.assertEqual(parent_node.to_html(), "<div><span class=\"my-class\">child1</span><p id=\"my-id\">child2</p></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_with_grandchildren_and_props(self):
        grandchild_node = LeafNode("b", "grandchild", props={"class": "my-class"})
        child_node = ParentNode("span", [grandchild_node], props={"id": "my-id"})
        parent_node = ParentNode("div", [child_node], props={"style": "color: red;"})
        self.assertEqual(
            parent_node.to_html(),
            "<div style=\"color: red;\"><span id=\"my-id\"><b class=\"my-class\">grandchild</b></span></div>",
        )


if __name__ == "__main__":
    unittest.main()