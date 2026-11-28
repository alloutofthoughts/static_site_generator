from enum import Enum
import re
from htmlnode import HTMLNode, ParentNode, LeafNode
from text_to_textnodes import text_to_textnodes
from textnode import TextNode, TextType, text_node_to_html_node

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def markdown_to_blocks(markdown: str) -> list[str]:

    raw_blocks: list = markdown.split("\n\n")
    clean_blocks: list = []

    for block in raw_blocks:
        stripped = block.strip()
        clean = stripped.strip("\n")
        if not clean.strip():
            continue
        else:
            clean_blocks.append(clean)

    return clean_blocks

def block_to_block_type(block: str) -> BlockType:
    if block == "" or block == None:
        raise Exception("Invalid input: block empty or None")
    if not isinstance(block, str):
        raise Exception("Invalid input: input is not a string")
    
    if bool(re.search(r"^#{1,6}\s.*?", block)):
        return BlockType.HEADING
    if bool(re.search(r"(?s)^`{3}\n.*?\n`{3}$", block)):
        return BlockType.CODE
    if quote_checker(block):
        return BlockType.QUOTE
    if unordered_list_checker(block):
        return BlockType.UNORDERED_LIST
    if ordered_list_checker(block):
        return BlockType.ORDERED_LIST
    else:
        return BlockType.PARAGRAPH

# helper functions for block_to_blocktype
def quote_checker(block: str) -> bool:
    list_block: list = block.split("\n")
    for line in list_block:
        if not bool(re.search(r"^>\s?", line)): 
            return False
        continue
    return True    

def unordered_list_checker(block: str) -> bool:
    list_block: list = block.split("\n")
    for line in list_block:
        if not line.startswith(f"- "): 
            return False
        continue
    return True 

def ordered_list_checker(block: str) -> bool:
    list_block: list = block.split("\n")
    counter: int = 1
    for line in list_block:
        if not line.startswith(f"{counter}. "):
            return False
        counter += 1
    return True

def markdown_to_html_node(markdown: str) -> ParentNode:
    blocks: list = markdown_to_blocks(markdown)

    html_nodes_list: list[ParentNode] = []
    for block in blocks:
        block_type: BlockType = block_to_block_type(block)
        if block_type == BlockType.HEADING:
            heading_node: ParentNode = ParentNode(heading_tag(block), text_to_children(block))
            html_nodes_list.append(heading_node)
            continue
        if block_type == BlockType.CODE:
            no_tag_block = block.removeprefix("```\n").removesuffix("```")
            text_node: TextNode = TextNode(no_tag_block, TextType.CODE)
            code_node: ParentNode = ParentNode("pre", [text_node_to_html_node(text_node)])
            html_nodes_list.append(code_node)
            continue
        if block_type == BlockType.QUOTE:
           quote_node: ParentNode = ParentNode("blockquote", text_to_children(block))
           html_nodes_list.append(quote_node)
           continue
        if block_type == BlockType.UNORDERED_LIST:
            ul_list_parent_node: ParentNode = ParentNode("ul", text_to_children(block))
            html_nodes_list.append(ul_list_parent_node)
            continue
        if block_type == BlockType.ORDERED_LIST:
            ol_list_parent_node: ParentNode = ParentNode("ol", text_to_children(block))
            html_nodes_list.append(ol_list_parent_node)
            continue
        else:
            paragraph_node: ParentNode = ParentNode("p", text_to_children(block))
            html_nodes_list.append(paragraph_node)
    
    return ParentNode("div", html_nodes_list)

#helper functions for markdown_to_html_node
def text_to_children(block: str) -> list[LeafNode]:
    block_type = block_to_block_type(block)
    if block_type == BlockType.HEADING:
        no_tag_heading_block: str = block.lstrip("# ")
        children_h: list[LeafNode] = text_to_html_node_wrapper(no_tag_heading_block)
        return children_h
    if block_type == BlockType.QUOTE: # problem wtih for line in block will go ever each character
        no_tag_quote_block: str = quote_stripper(block)
        children_q: list[LeafNode] = text_to_html_node_wrapper(no_tag_quote_block)
        return children_q
    if block_type == BlockType.UNORDERED_LIST:
        stripped_lines: list[str] = ul_stripper(block)
        children_ul: list[ParentNode] = []
        for line in stripped_lines:
            ul_line_node = ParentNode("li", text_to_html_node_wrapper(line))
            children_ul.append(ul_line_node)
        return children_ul
    if block_type == BlockType.ORDERED_LIST:
        stripped_lines: list[str] = ol_stripper(block)
        children_ol: list[ParentNode] = []
        for line in stripped_lines:
            ol_line_node: ParentNode = ParentNode("li", text_to_html_node_wrapper(line))
            children_ol.append(ol_line_node)
        return children_ol
    else:
        paragraph_block: str = ' '.join(block.split())
        return text_to_html_node_wrapper(paragraph_block)

def heading_tag(block: str) -> str:
    count: int = len(block) - len(block.lstrip("#"))
    return f"h{count}"

def quote_stripper(block: str) -> str:
    lines: list[str] = block.split("\n")
    stripped: str = []
    for line in lines:
        s_line = line.lstrip(">").lstrip()
        stripped.append(s_line)
    return "\n".join(stripped)

def ul_stripper(block: str) -> str:
    lines: list[str] = block.split("\n")
    stripped: str = []
    for line in lines:
        s_line = line.removeprefix("- ")
        stripped.append(s_line)
    return stripped

def ol_stripper(block: str) -> str:
    lines: list[str] = block.split("\n")
    stripped: str = []
    for line in lines:
        s_line = re.sub(r"^.*?\. ", "", line)
        stripped.append(s_line)
    return stripped

def text_to_html_node_wrapper(line: str) -> list[LeafNode]:
    text_nodes_list: list[TextNode] = text_to_textnodes(line)
    html_nodes_list: list[LeafNode] = []
    for node in text_nodes_list:
        html_node: LeafNode = text_node_to_html_node(node)
        html_nodes_list.append(html_node)
    return html_nodes_list
