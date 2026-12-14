import unittest

from block_functions import BlockType, block_to_block_type, markdown_to_blocks


class TestBlockFunctions(unittest.TestCase):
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

    def test_markdown_to_blocks2(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items

This is a simple line \n with nothing wrong with it
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
                "This is a simple line \n with nothing wrong with it"
            ],
        )

    def test_markdown_to_blocks_newlines(self):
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

    def test_block_to_block_type_paragraph(self):
        md = "This is **bolded** paragraph"
        block_type = block_to_block_type(md)
        self.assertEqual(BlockType.PARAGRAPH, block_type)

    def test_block_to_block_type_code(self):
        md = "```\nThis is supposed to be a code block.\nAssume random code snippet here please.\nI ain't writing it\n```"
        block_type = block_to_block_type(md)
        self.assertEqual(BlockType.CODE, block_type)

    def test_block_to_block_type_heading(self):
        md = "# This is a heading"
        block_type = block_to_block_type(md)
        self.assertEqual(BlockType.HEADING, block_type)

    def test_block_to_block_type_heading_2(self):
        md = "## This is a heading"
        block_type = block_to_block_type(md)
        self.assertEqual(BlockType.HEADING, block_type);

    def test_block_to_block_type_heading_3(self):
        md = "####### This is not a heading"
        block_type = block_to_block_type(md)
        self.assertEqual(BlockType.PARAGRAPH, block_type)

    def test_block_to_block_type_heading_4(self):
        md = "###This is not a heading"
        block_type = block_to_block_type(md)
        self.assertEqual(BlockType.PARAGRAPH, block_type)

    def test_block_to_block_type_quote(self):
        md = "> This is a quote\n> This quote continues"
        block_type = block_to_block_type(md)
        self.assertEqual(BlockType.QUOTE, block_type)

    def test_block_to_block_type_quote_2(self):
        md = ">This is a quote"
        block_type = block_to_block_type(md)
        self.assertEqual(BlockType.QUOTE, block_type)

    def test_block_to_block_type_unordered_list(self):
        md = "- This is the first list item in a list block\n- This is a list item\n- This is another list item"
        block_type = block_to_block_type(md)
        self.assertEqual(BlockType.UNORDERED_LIST, block_type)

    def test_block_to_block_type_unordered_list_2(self):
        md = "- This is the first list item in a list block\n- This is a list item\nThis is another list item"
        block_type = block_to_block_type(md)
        self.assertEqual(BlockType.PARAGRAPH, block_type)

    def test_block_to_block_type_unordered_list_3(self):
        md = "-This is the first list item in a list block\n-This is a list item\n-This is another list item"
        block_type = block_to_block_type(md)
        self.assertEqual(BlockType.PARAGRAPH, block_type)

    def test_block_to_block_type_ordered_list(self):
        md = "1. This is the first list item in a list block\n2. This is a list item\n3. This is another list item"
        block_type = block_to_block_type(md)
        self.assertEqual(BlockType.ORDERED_LIST, block_type)

    def test_block_to_block_type_ordered_list_2(self):
        md = "1.This is the first list item in a list block\n2.This is a list item\n3.This is another list item"
        block_type = block_to_block_type(md)
        self.assertEqual(BlockType.PARAGRAPH, block_type)

    def test_block_to_block_type_ordered_list_3(self):
        md = "1. This is the first list item in a list block\n3. This is a list item\n2. This is another list item"
        block_type = block_to_block_type(md)
        self.assertEqual(BlockType.PARAGRAPH, block_type)
if __name__ == "__main__":
    unittest.main()
