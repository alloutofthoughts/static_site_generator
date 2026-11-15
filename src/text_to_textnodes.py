from split_delimiter import split_nodes_delimiter
from split_images_links import split_nodes_link, split_nodes_image
from textnode import TextType, TextNode

def text_to_textnodes(text: str) -> list[TextNode]:
    
    if not text.strip():
        raise Exception("Invalid input: add input")

    if not isinstance(text, str):
        raise Exception("Invalid input: add input as string type")
    
    node: list[TextNode] = [TextNode(text, TextType.TEXT)]

    node = split_nodes_delimiter(node, "**", TextType.BOLD)
    node = split_nodes_delimiter(node, "_", TextType.ITALIC)
    node = split_nodes_delimiter(node, "`", TextType.CODE)
    node = split_nodes_image(node)
    node = split_nodes_link(node)

    return node
                      