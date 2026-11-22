from enum import Enum
import re
from htmlnode import HTMLNode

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

def markdown_to_html_node(markdown: str) -> HTMLNode:
    