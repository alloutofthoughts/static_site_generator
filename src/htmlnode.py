class HTMLNode:
    def __init__(self, 
                 tag: str | None = None,
                 value: str | None = None, 
                 children: list["HTMLNode"] | None = None,
                 props: dict[str, str] | None = None):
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
            result = result + f'{key}="{value}" '
        return result

    def __repr__(self):
        return f"HTMLNode({self.tag!r}, {self.value!r}, {self.children!r}, {self.props!r})"


