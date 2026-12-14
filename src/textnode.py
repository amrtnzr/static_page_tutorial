from enum import Enum

class TextType(Enum):
    TEXT = 1
    BOLD = 2
    ITALIC = 3
    CODE = 4
    LINK = 5
    IMAGE = 6

class TextNode():
    def __init__(self, text, text_type, url = None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other):
        if isinstance(self, TextNode):
            return (self.text == other.text and self.text_type == other.text_type and self.url == other.url)
        else:   
            return False

    def __repr__(self):
        return f"TextNode(TEXT, TEXTYPE, URL)"


