import os
from pathlib import Path

from block_functions import markdown_to_html_node


def extract_title(markdown: str) -> str:
    lines = markdown.split("\n")
    for line in lines:
        if line.startswith("# "):
            title_tag_index = line.find("# ")
            return line[title_tag_index+2:]
    raise Exception("Document's title not found!")

def generate_page(from_path: str, template_path: str, dest_path: str, basepath: str):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    try:
        # read md file and template file
        file_content: str
        template: str
        with open(from_path, "r") as f:
            file_content = f.read()
        with open(template_path, "r") as f:
            template = f.read()

        # convert md to html
        node = markdown_to_html_node(file_content)
        html = node.to_html()
        title = extract_title(file_content)

        # inject title and content in the template
        update_title = template.replace("{{ Title }}", title)
        update_content = update_title.replace("{{ Content }}", html)
        update_href = update_content.replace('href="/', f'href="{basepath}')
        update_src = update_href.replace('src="/', f'src="{basepath}')

        # make any necessary directories
        dir = os.path.dirname(dest_path)
        if dir != " ":
            os.makedirs(dir, exist_ok=True)

        # write html page
        with open(dest_path, "w") as f:
            f.write(update_src)

    except Exception as e:
        print(e)

def generate_pages_recursive(dir_path_content: str, template_path: str, dest_dir_path: str, basepath: str) -> str:

    # Validate path
    abs_from_path = os.path.abspath(dir_path_content)
    abs_dest_path = os.path.abspath(dest_dir_path)
    abs_template_path = os.path.abspath(template_path)
    if not os.path.exists(abs_from_path):
        return f"Erorr: {dir_path_content} does not exist"
    if not os.path.exists(abs_template_path):
        return f"Erorr: {template_path} does not exist"
    if not os.path.isfile(abs_template_path):
        return f"Error: {template_path} is not a file"

    # Generate all pages at the source
    items = os.listdir(abs_from_path)
    for item in items:
        item_path = os.path.normpath(os.path.join(abs_from_path, item))
        is_file = os.path.isfile(item_path)
        item_dest_path = os.path.normpath(os.path.join(abs_dest_path, item))
        if is_file:
            html_path = Path(item_dest_path).with_suffix(".html")
            generate_page(item_path, abs_template_path, str(html_path), basepath)
        else:
            generate_pages_recursive(item_path, abs_template_path, item_dest_path, basepath)

    return "All pages generated successfully"
