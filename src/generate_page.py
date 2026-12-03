import os
from pathlib import Path
from BlockType import markdown_to_html_node
from htmlnode import HTMLNode, ParentNode, LeafNode
from extract_title import extract_title

def generate_page(base_path: str, from_path: str | Path, template_path: str, dest_path: str | Path) -> None:
	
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
	temp_content = temp_content.replace('href="/', f'href="{base_path}')
	temp_content = temp_content.replace('src="/', f'src="{base_path}')

	with open(dest_path, 'w', encoding="utf-8") as full_html:
		full_html.write(temp_content)

	return

def generate_pages_recursive(base_path, dir_path_content, template_path, dest_dir_path) -> None:
		
	src_dir_path = Path(dir_path_content)
	dst_dir_path = Path(dest_dir_path)
	dir_path_content_list: list[str] = os.listdir(dir_path_content)

	if not dir_path_content_list:
		return
	
	for item in dir_path_content_list:
		src_item_path: Path = src_dir_path / item
		dst_item_path: Path = dst_dir_path / item

		if src_item_path.is_file() and src_item_path.suffix.lower() == ".md":
			dst_item_path = dst_item_path.with_suffix(".html")
			dst_item_path.parent.mkdir(parents=True, exist_ok=True)
			generate_page(base_path, src_item_path, template_path, dst_item_path)
		else:
			if not src_item_path.is_dir():
				raise Exception(f"Error: {src_item_path} is not a file or directory")
			dst_item_path.mkdir(parents=True, exist_ok=True)
			generate_pages_recursive(base_path, src_item_path, template_path, dst_item_path)
	
	return