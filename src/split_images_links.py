from extract_images_links import extract_markdown_images, extract_markdown_links
from textnode import TextNode, TextType

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for node in old_nodes:
        images: list[tuple] = extract_markdown_images(node.text)
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
        elif images == []:
            new_nodes.append(node)
        else:

            remainder = node.text
            for image in images:

                image_node: TextNode = TextNode(image[0], TextType.IMAGE, image[1])
                if not remainder.strip():       #checks if remainder is empty
                    new_nodes.append(image_node)
                    break

                split: list = remainder.split(f"![{image[0]}]({image[1]})", maxsplit=1)

                if not split[0].strip():        #checks if the first split part is empty
                    new_nodes.append(image_node)
                    remainder = split[1]
                    continue

                new_nodes.extend([TextNode(split[0], TextType.TEXT), image_node])
                remainder = split[1]

            if remainder.strip():
                new_nodes.append(TextNode(remainder, TextType.TEXT))
            else:
                continue             

    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for node in old_nodes:
        links: list[tuple] = extract_markdown_links(node.text)
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
        elif links == []:
            new_nodes.append(node)
        else:

            remainder = node.text
            for link in links:

                link_node: TextNode = TextNode(link[0], TextType.LINK, link[1])
                if not remainder.strip():       #checks if remainder is empty
                    new_nodes.append(link_node)
                    break

                split: list = remainder.split(f"[{link[0]}]({link[1]})", maxsplit=1)

                if not split[0].strip():        #checks if the first split part is empty
                    new_nodes.append(link_node)
                    remainder = split[1]
                    continue

                new_nodes.extend([TextNode(split[0], TextType.TEXT), link_node])
                remainder = split[1]

            if remainder.strip():
                new_nodes.append(TextNode(remainder, TextType.TEXT))
            else:
                continue             

    return new_nodes