import unittest
from textnode import TextNode, TextType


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

if __name__ == "__main__":
    unittest.main()