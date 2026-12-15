import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode
from textnode import TextNode, TextType
from other_functions import split_nodes_delimiter


class Test_other_functions(unittest.TestCase):
    def test_split_nodes_delimiter(self):
        
        node = TextNode("Hello **world!** This is a test.", TextType.TEXT)
        expected_output = [
            TextNode("Hello ", TextType.TEXT),
            TextNode("world!", TextType.BOLD),
            TextNode(" This is a test.", TextType.TEXT),
        ]

        self.assertEqual(split_nodes_delimiter([node], "**", TextType.BOLD), expected_output)