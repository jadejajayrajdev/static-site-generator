from enum import Enum

from functions import text_to_textnodes
from htmlnode import HTMLNode
from leafnode import LeafNode
from parentnode import ParentNode
from textnode import text_node_to_html_node


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def markdown_to_blocks(markdown: str) -> list[str]:
    if not markdown:
        return []
    block_list = markdown.split("\n\n")
    result = []
    for block in block_list:
        block = block.strip()
        if len(block) != 0:
            result.append(block)
    return result

def block_to_block_type(block: str) -> BlockType:
    lines = block.split("\n")
    if block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    if len(lines) > 1 and lines[0].startswith("```") and lines[-1] == "```":
        return BlockType.CODE
    if block.startswith(">"):
        for line in lines:
            if not line.startswith(">"):
               return BlockType.PARAGRAPH
        return BlockType.QUOTE
    if block.startswith("-"):
        for line in lines:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH
        return BlockType.UNORDERED_LIST
    if block.startswith("1. "):
        num = 1
        for line in lines:
            if not line.startswith(f"{num}. "):
                return BlockType.PARAGRAPH
            num += 1
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH

def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)
    children: list[HTMLNode] = []
    for block in blocks:
        block_type = block_to_block_type(block)
        match block_type:
            case BlockType.PARAGRAPH:
                children.append(parent_paragraph(block))
            case BlockType.HEADING:
                children.append(parent_heading(block))
            case BlockType.CODE:
                children.append(parent_code(block))
            case BlockType.QUOTE:
                children.append(parent_quote(block))
            case BlockType.UNORDERED_LIST:
                children.append(parent_unordered_list(block))
            case BlockType.ORDERED_LIST:
                children.append(parent_ordered_list(block))

    result: HTMLNode = ParentNode("div", children)
    return result

def get_leaf_nodes(text: str) -> list[HTMLNode]:
    text_nodes = text_to_textnodes(text)
    leaf_nodes: list[HTMLNode] = []
    for text_node in text_nodes:
        leaf_nodes.append(text_node_to_html_node(text_node))
    return leaf_nodes

def parent_paragraph(block: str) -> HTMLNode:
    new_block = block.replace("\n", " ")
    children = get_leaf_nodes(new_block)
    return ParentNode("p", children)

def parent_heading(block: str) -> HTMLNode:
    count = 0
    while block[count] == "#":
        count += 1
    if count + 1 >= len(block):
        raise ValueError("Invalid heading syntax received")

    text = block[count + 1:]
    children = get_leaf_nodes(text)
    return ParentNode(f"h{count}", children)

def parent_code(block: str) -> HTMLNode:
    lines = block.split("\n")
    lines[-1] = ""
    new_lines = lines[1:]
    new_block = "\n".join(new_lines)
    child_node = LeafNode("code", new_block)
    return ParentNode("pre", [child_node])

def parent_quote(block: str) -> HTMLNode:
    lines = block.split("\n")
    new_lines = []
    for line in lines:
        if not line.startswith(">"):
            raise ValueError("Invalid quote block syntax received")
        new_lines.append(line.lstrip(">").strip())
    new_block = " ".join(new_lines)
    children = get_leaf_nodes(new_block)
    return ParentNode("blockquote", children)

def parent_unordered_list(block: str) -> HTMLNode:
    items = block.split("\n")
    list_item: list[HTMLNode] = []
    for item in items:
        text = item[2:]
        children = get_leaf_nodes(text)
        list_item.append(ParentNode("li", children))
    return ParentNode("ul", list_item)

def parent_ordered_list(block: str) -> HTMLNode:
    items = block.split("\n")
    list_item: list[HTMLNode] = []
    for item in items:
        parts = item.split(". ", 1)
        text = parts[1]
        children = get_leaf_nodes(text)
        list_item.append(ParentNode("li", children))
    return ParentNode("ol", list_item)
