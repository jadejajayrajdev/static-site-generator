import re

from textnode import TextNode, TextType


def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []

    for node in old_nodes:
        result = []
        if node.text_type is not TextType.TEXT:
            result.append(node)
            continue
        node_list = node.text.split(delimiter)
        if len(node_list) % 2 == 0:
            raise Exception("Invalid Markdown syntax received")
        for i in range(len(node_list)):
            if node_list[i] == "":
                continue
            if i % 2 == 0:
                result.append(TextNode(node_list[i], TextType.TEXT))
            else:
                result.append(TextNode(node_list[i], text_type))
        new_nodes.extend(result)

    return new_nodes

def extract_markdown_images(text: str) -> list[tuple]:
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def extract_markdown_links(text: str) -> list[tuple]:
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
