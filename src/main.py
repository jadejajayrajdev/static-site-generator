import sys

from copystatic import copy_static_to_public
from generate_page import generate_pages_recursive

STATIC_DIR = "static"
DOCS_DIR = "docs"
CONTENT_DIR = "content"
TEMPLATE_DIR = "template.html"

def main():

    basepath = "/"
    if len(sys.argv) > 2:
        print("Error: Invalid number of arguments provided")
    if len(sys.argv) == 2:
        basepath = sys.argv[1]

    result = copy_static_to_public(STATIC_DIR, DOCS_DIR)
    print(result)
    generate_result = generate_pages_recursive(CONTENT_DIR, TEMPLATE_DIR, DOCS_DIR, basepath)
    print(generate_result)
if __name__ == "__main__":
    main()
