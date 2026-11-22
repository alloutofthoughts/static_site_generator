import unittest
from markdown_to_blocks import markdown_to_blocks
from BlockType import BlockType, block_to_block_type

class TestTextNode(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph





This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_block_to_block_type(self):
        heading_block = "### then some text\nsome more text"
        code_block = "```\nsome code\nsome more code\nmore again\n```"
        quote_block = ">some quote\n>continued quote\n>more quote again"
        unordered_list_block = "- some item\n- another item\n- more item again"
        ordered_list_block = "1. some item\n2. another item\n3. more item again"
        paragraph_block = "some item\nanother item\nmore item again"
        
        heading_type = block_to_block_type(heading_block)
        code_type = block_to_block_type(code_block)
        quote_type = block_to_block_type(quote_block)
        unordered_list_type = block_to_block_type(unordered_list_block)
        ordered_list_type = block_to_block_type(ordered_list_block)
        paragraph_type = block_to_block_type(paragraph_block)

        self.assertEqual(BlockType.HEADING, heading_type)
        self.assertEqual(BlockType.CODE, code_type)
        self.assertEqual(BlockType.QUOTE, quote_type)
        self.assertEqual(BlockType.UNORDERED_LIST, unordered_list_type)
        self.assertEqual(BlockType.ORDERED_LIST, ordered_list_type)
        self.assertEqual(BlockType.PARAGRAPH, paragraph_type)