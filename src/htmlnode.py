

class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("Subclasses must override the to_html method to implement HTML rendering.")

    def props_to_html(self):
        if self.props is None:
            return ""
        return " ".join(f'{key}="{value}"' for key, value in self.props.items())

    def __repr__(self):
        return f"HTMLNode(tag={self.tag}, value={self.value}, children={self.children}, props={self.props})"

class LeafNode(HTMLNode):
    def __init__(self, tag=None, value=None, props=None):
        super().__init__(tag=tag, value=value, children=None, props=props)

    def to_html(self):
        if self.value is None:
            raise ValueError("LeafNode must have a value to render as HTML.")
        if self.tag is None:
            return str(self.value)
        #si tiene propiedades hay que dejar el espacio entre el tag y las propiedades, si no tiene propiedades no hay que dejar espacio
        props_str = self.props_to_html()
        if props_str:
            return f"<{self.tag} {props_str}>{self.value}</{self.tag}>"
        else:
            return f"<{self.tag}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"LeafNode(tag={self.tag}, value={self.value}, props={self.props})"

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag=tag, children=children, props=props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("There is no tag specified for this ParentNode")
        if self.children is None:
            raise ValueError("ParentNode must have children to render as HTML.")
        #si tiene propiedades hay que dejar el espacio entre el tag y las propiedades, si no tiene propiedades no hay que dejar espacio (de nuevo)
        if self.props:
            return f"<{self.tag} {self.props_to_html()}>{''.join(child.to_html() for child in self.children)}</{self.tag}>"
        else:
            return f"<{self.tag}>{''.join(child.to_html() for child in self.children)}</{self.tag}>"

    