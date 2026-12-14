from textnode import TextNode, TextType

def main():
    # Create a TextNode instance
    text_node1 = TextNode("Hello, World!", "greetings", "https://example.com")
    text_node2 = TextNode("Hello, World!", "greetings pal", "https://anotherexample.com")
    text_node3 = TextNode("Goodbye, World!", "farewell")

    # Print the TextNode instances
    print(f"TextNode(1): {text_node1.text}, {text_node1.text_type}, {text_node1.url}")
    print(f"TextNode(2): {text_node2.text}, {text_node2.text_type}, {text_node2.url}")
    print(f"TextNode(3): {text_node3.text}, {text_node3.text_type}, {text_node3.url}")


if __name__ == "__main__":
    main()