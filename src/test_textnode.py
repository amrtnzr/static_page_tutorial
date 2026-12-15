import unittest
from textnode import TextNode, TextType, text_node_to_html_node


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)
        self.assertNotEqual(node, TextNode("This is a different text node", TextType.BOLD))
        node3 = TextNode("This is a text node", TextType.ITALIC, "https://example.com")
        node4 = TextNode("This is a text node", TextType.ITALIC, "https://example.com")
        self.assertEqual(node3, node4)
        self.assertNotEqual(node3, TextNode("This is a text node", TextType.ITALIC, "https://different.com"))
        self.assertNotEqual(node2, TextNode("This is a text node", TextType.BOLD, "https://example.com"))
        self.assertEqual(node2.url, None)
        self.assertNotEqual(node3.url, None)

    def test_node_to_html_node_1(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

        node_bold = TextNode("This is a bold text node", TextType.BOLD)
        html_node_bold = text_node_to_html_node(node_bold)
        self.assertEqual(html_node_bold.tag, "b")
        self.assertEqual(html_node_bold.value, "This is a bold text node")

        node_italic = TextNode("This is an italic text node", TextType.ITALIC)
        html_node_italic = text_node_to_html_node(node_italic)
        self.assertEqual(html_node_italic.tag, "i")
        self.assertEqual(html_node_italic.value, "This is an italic text node")

        node_code = TextNode("This is a code text node", TextType.CODE)
        html_node_code = text_node_to_html_node(node_code)
        self.assertEqual(html_node_code.tag, "code")
        self.assertEqual(html_node_code.value, "This is a code text node")

        node_link = TextNode("This is a link text node", TextType.LINK, "https://example.com")
        html_node_link = text_node_to_html_node(node_link)
        self.assertEqual(html_node_link.tag, "a")
        self.assertEqual(html_node_link.value, "This is a link text node")
        self.assertEqual(html_node_link.props, {"href": "https://example.com"})

        node_image = TextNode("This is an image text node", TextType.IMAGE, "https://example.com/image.jpg")
        html_node_image = text_node_to_html_node(node_image)
        self.assertEqual(html_node_image.tag, "img")
        self.assertEqual(html_node_image.props, {"src": "https://example.com/image.jpg", "alt": "This is an image text node"})


if __name__ == "__main__":
    unittest.main()