from website_functions import copy_static_to_public


def main():
    result = copy_static_to_public("static", "public")
    print(result)

if __name__ == "__main__":
    main()
