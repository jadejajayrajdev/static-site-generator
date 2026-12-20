from copystatic import copy_static_to_public
from generate_page import generate_pages_recursive

STATIC_DIR = "static"
PUBLIC_DIR = "public"
CONTENT_DIR = "content"
TEMPLATE_DIR = "template.html"

def main():
    result = copy_static_to_public(STATIC_DIR, PUBLIC_DIR)
    print(result)
    generate_result = generate_pages_recursive(CONTENT_DIR, TEMPLATE_DIR, PUBLIC_DIR)
    print(generate_result)
if __name__ == "__main__":
    main()
