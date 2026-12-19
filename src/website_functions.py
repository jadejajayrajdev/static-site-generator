import os
import shutil


def copy_static_to_public(static_dir: str, public_dir: str) -> str:

    # Validate paths
    abs_static_dir = os.path.abspath(static_dir)
    abs_public_dir = os.path.abspath(public_dir)
    if not os.path.exists(abs_static_dir):
        return f"Erorr: {static_dir} does not exist"
    if not os.path.isdir(abs_static_dir):
        return f"Error: {static_dir} is not a directory"

    # Remove everything from destination directory if it already exists
    if os.path.exists(abs_public_dir) and os.path.isdir(abs_public_dir):
        try:
            shutil.rmtree(abs_public_dir)
        except Exception as e:
            return f"Error: {e}"

    # Recursively copy everything from source to destination directory
    try:
        os.mkdir(abs_public_dir)
        copy_everything(abs_static_dir, abs_public_dir)
    except Exception as e:
        return f"Error: {e}"

    return "Source copied to destination successfully!"

def copy_everything(source: str, dest: str):
    children = os.listdir(source)
    for child in children:
        child_path = os.path.normpath(os.path.join(source, child))
        is_dir = os.path.isdir(child_path)
        is_file = os.path.isfile(child_path)
        if is_dir:
            new_dest_dir = os.path.normpath(os.path.join(dest, child))
            os.mkdir(new_dest_dir)
            copy_everything(child_path, new_dest_dir)
        elif is_file:
            shutil.copy(child_path, os.path.normpath(os.path.join(dest, child)))
        else:
            raise Exception("Error: Item at source is not a file nor a directory")
