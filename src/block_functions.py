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
