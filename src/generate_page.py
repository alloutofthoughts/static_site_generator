from BlockType import markdown_to_html_node
from htmlnode import HTMLNode, ParentNode, LeafNode
from extract_title import extract_title

def generate_page(from_path: str, template_path: str, dest_path) -> None:
    
    print(f'Generating page from {from_path} to {dest_path} using {template_path}')

    with open(from_path, encoding="utf-8") as f:
        md_content: str = f.read()

    with open(template_path, encoding="utf-8") as t:
        temp_content: str = t.read()

    md_content_node: ParentNode = markdown_to_html_node(md_content)
    html_content: str = md_content_node.to_html()
    title: str = extract_title(md_content)

    temp_content = temp_content.replace("{{ Title }}", title)
    temp_content = temp_content.replace("{{ Content }}", html_content)

    with open(dest_path, 'w', encoding="utf-8") as full_html:
        full_html.write(temp_content)

    return