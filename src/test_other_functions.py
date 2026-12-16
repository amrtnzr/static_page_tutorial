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

        node2 = TextNode("This is a **test** with **multiple** delimiters.", TextType.TEXT)
        expected_output2 = [
            TextNode("This is a ", TextType.TEXT),
            TextNode("test", TextType.BOLD),
            TextNode(" with ", TextType.TEXT),
            TextNode("multiple", TextType.BOLD),
            TextNode(" delimiters.", TextType.TEXT),
        ]
        self.assertEqual(split_nodes_delimiter([node2], "**", TextType.BOLD), expected_output2)

        node3 = TextNode("This is a `test` with `multiple` delimiters.", TextType.TEXT)
        expected_output3 = [
            TextNode("This is a ", TextType.TEXT),
            TextNode("test", TextType.CODE),
            TextNode(" with ", TextType.TEXT),
            TextNode("multiple", TextType.CODE),
            TextNode(" delimiters.", TextType.TEXT),
            ]
        self.assertEqual(split_nodes_delimiter([node3], "`", TextType.CODE), expected_output3)

        node4 = TextNode("This is a _test_ with _multiple_ delimiters.", TextType.TEXT)
        expected_output4 = [
            TextNode("This is a ", TextType.TEXT),
            TextNode("test", TextType.ITALIC),
            TextNode(" with ", TextType.TEXT),
            TextNode("multiple", TextType.ITALIC),
            TextNode(" delimiters.", TextType.TEXT),
            ]
        self.assertEqual(split_nodes_delimiter([node4], "_", TextType.ITALIC), expected_output4)