class HTMLNode:
    def __init__(self, 
                 tag: str | None = None,
                 value: str | None = None, 
                 children: list["HTMLNode"] | None = None,
                 props: dict[str, str] | None = None) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def __eq__(self, other) -> bool:
        if not isinstance(other, HTMLNode):
            return NotImplemented
        return self.tag == other.tag and self.value == other.value and self.children == other.children and self.props == other.props
    

    def to_html(self):
        raise Exception(NotImplementedError)

    def props_to_html(self):
        if self.props is None or not self.props:
            return ""
        result: str = " "
        for key in self.props:
            value = self.props[key]
            result += f'{key}="{value}"'
        return result

    def __repr__(self):
        return f"HTMLNode({self.tag!r}, {self.value!r}, {self.children!r}, {self.props!r})"


class LeafNode(HTMLNode):
    def __init__(self, tag: str | None, 
                 value: str | None, 
                 props: dict[str, str] | None = None) -> None:
        super().__init__(tag = tag, 
                         value = value, 
                         children = None, 
                         props = props)

    def to_html(self) -> str:
        if self.value is None:
            print(self.tag, repr(self.value), self.props)
            raise ValueError("Invalid LeafNode: no value")
        if self.tag is None:
            return self.value
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"LeafNode({self.tag!r}, {self.value!r}, {self.props!r})"    
                    
    def __eq__(self, other) -> bool:
        if not isinstance(other, LeafNode):
            return NotImplemented
        return self.tag == other.tag and self.value == other.value and self.props == other.props

class ParentNode(HTMLNode):
    def __init__(self, tag: str | None, 
                 children: list["HTMLNode"] | None, 
                 props: dict[str, str] | None = None) -> None:
            super().__init__(tag = tag, value = None, children = children, props = props)

    def to_html(self) -> str:
            if self.tag is None:
                raise ValueError("Invalid ParentNode: no tag")
            if self.children is None:
                raise ValueError("Invalid ParentNode: no children")
            result: str = ""
            for child in self.children:
                result += child.to_html()
            return f"<{self.tag}{self.props_to_html()}>{result}</{self.tag}>"
                

    def __repr__(self):
            return f"ParentNode({self.tag!r}, {self.children!r}, {self.props!r})"

    def __eq__(self, other) -> bool:
            if not isinstance(other, ParentNode):
                return NotImplemented
            return self.tag == other.tag and self.children == other.children and self.props == other.props 