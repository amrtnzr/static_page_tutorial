from textnode import TextNode

def main():
    # Create a TextNode instance
    text_node1 = TextNode("Hello, World!", "greetings", "https://example.com")
    text_node2 = TextNode("Hello, World!", "greetings pal", "https://anotherexample.com")
    text_node3 = TextNode("Goodbye, World!", "farewell")

    # Print the TextNode instances
    print(f"TextNode({text_node1.value:text}, {text_node1.value:text_type}, {text_node1.value:url})")
    print(f"TextNode({text_node2.value:text}, {text_node2.value:text_type}, {text_node2.value:url})")
    print(f"TextNode({text_node3.value:text}, {text_node3.value:text_type}, {text_node3.value:url})")


if __name__ == "__main__":
    main()