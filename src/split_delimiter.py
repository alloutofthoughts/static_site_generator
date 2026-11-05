from textnode import TextType, TextNode

def split_nodes_delimiter(old_nodes: list[TextNode], 
                          delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes: list = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.extend([node])
        else:
            split_node: list = node.text.split(delimiter)
            if len(split_node) % 2 == 0:
                raise Exception(f"Invalid Markdown syntax: missing '{delimiter}'")
            for text in split_node:
                if text == "":
                    continue
                if split_node.index(text) % 2 == 0:
                    new_nodes.extend([TextNode(text, TextType.TEXT)])
                else:
                    new_nodes.extend([TextNode(text, text_type)])
    return new_nodes