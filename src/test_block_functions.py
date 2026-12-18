import unittest

from block_functions import (
    BlockType,
    block_to_block_type,
    markdown_to_blocks,
    markdown_to_html_node,
)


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

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )


    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_heading(self):
        md = "#### This is a giant heading!"
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(html, "<div><h4>This is a giant heading!</h4></div>")

    def test_quote(self):
        md = """
> This is a giant quote block
> with some inspirational stuff
> You better be inspired!
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(html, "<div><blockquote>This is a giant quote block with some inspirational stuff You better be inspired!</blockquote></div>")

    def test_unordered_list(self):
        md = """
- This is item 1
- This is item 2
- This is item 3
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(html, "<div><ul><li>This is item 1</li><li>This is item 2</li><li>This is item 3</li></ul></div>")

    def test_ordered_list(self):
        md = """
1. This is item 1
2. This is item 2
3. This is item 3
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(html, "<div><ol><li>This is item 1</li><li>This is item 2</li><li>This is item 3</li></ol></div>")

    def test_all_block_types(self):
        md = """
#### A heading with **bold**

This is a paragraph with _italic_ text and `code` here
spanning two lines

```
code block where the _inline_ text
should **remain** as it is
```

> A quote that is
> across two lines

- Item 1
- Item 2
- Item 3

1. First
2. Second
3. Third
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div>"
            "<h4>A heading with <b>bold</b></h4>"
            "<p>This is a paragraph with <i>italic</i> text and <code>code</code> here spanning two lines</p>"
            "<pre><code>code block where the _inline_ text\nshould **remain** as it is\n</code></pre>"
            "<blockquote>A quote that is across two lines</blockquote>"
            "<ul><li>Item 1</li><li>Item 2</li><li>Item 3</li></ul>"
            "<ol><li>First</li><li>Second</li><li>Third</li></ol>"
            "</div>"
        )

if __name__ == "__main__":
    unittest.main()
