import os

from core.config import MAX_CHARS


def get_file_content(working_dir, file_path):
    abs_working_dir = os.path.abspath(working_dir)
    abs_file_path = os.path.abspath(os.path.join(working_dir, file_path))

    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: "{file_path}" is not in the working directory'
    
    if not os.path.isfile(abs_file_path):
        return f'Error: "{file_path}" is not a file'
    
    file_content = ""

    try:
        with open(abs_file_path, "r") as f:
            file_content = f.read(MAX_CHARS)
            if len(file_content) >= MAX_CHARS:
                file_content += (
                    f'[...File "{file_path}" truncated at 10000 characters]'
                )

        return file_content
    
    except Exception as e:
        return f"Exception reading file: {e}"