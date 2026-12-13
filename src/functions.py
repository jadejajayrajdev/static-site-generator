import re

from textnode import TextNode, TextType


def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []

    for node in old_nodes:
        result = []
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        node_list = node.text.split(delimiter)
        if len(node_list) % 2 == 0:
            raise ValueError("Invalid Markdown syntax received")
        for i in range(len(node_list)):
            if node_list[i] == "":
                continue
            if i % 2 == 0:
                result.append(TextNode(node_list[i], TextType.TEXT))
            else:
                result.append(TextNode(node_list[i], text_type))
        new_nodes.extend(result)

    return new_nodes

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        images = extract_markdown_images(node.text)
        if len(images) == 0:
            new_nodes.append(node)
            continue
        remaining_text = node.text
        for image in images:
            parts = remaining_text.split(f"![{image[0]}]({image[1]})", 1)
            if len(parts) != 2:
                raise ValueError("Invalid markdown syntax received")
            if parts[0] != "":
                new_nodes.append(TextNode(parts[0], TextType.TEXT))
            new_nodes.append(TextNode(image[0], TextType.IMAGE, image[1]))
            remaining_text = parts[1]
        if remaining_text != "":
            new_nodes.append(TextNode(remaining_text, TextType.TEXT))
    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []

    for node in old_nodes:
        if node.text_type is not TextType.TEXT:
            new_nodes.append(node)
            continue
        links = extract_markdown_links(node.text)
        if len(links) == 0:
            new_nodes.append(node)
            continue
        remaining_text = node.text
        for link in links:
            parts = remaining_text.split(f"[{link[0]}]({link[1]})", 1)
            if parts[0] != "":
                new_nodes.append(TextNode(parts[0], TextType.TEXT))
            new_nodes.append(TextNode(link[0], TextType.LINK, link[1]))
            remaining_text = parts[1]
        if remaining_text != "":
            new_nodes.append(TextNode(remaining_text, TextType.TEXT))
    return new_nodes

def extract_markdown_images(text: str) -> list[tuple]:
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def extract_markdown_links(text: str) -> list[tuple]:
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def text_to_textnodes(text: str) -> list[TextNode]:
    full_string = TextNode(text, TextType.TEXT)
    bold_pass = split_nodes_delimiter([full_string], "**", TextType.BOLD_TEXT)
    italic_pass = split_nodes_delimiter(bold_pass, "_", TextType.ITALIC_TEXT)
    code_pass = split_nodes_delimiter(italic_pass, "`", TextType.CODE_TEXT)
    image_pass = split_nodes_image(code_pass)
    final = split_nodes_link(image_pass)
    return final
