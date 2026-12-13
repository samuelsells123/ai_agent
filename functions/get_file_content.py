import os
import sys

sys.path.append('../config.py')

from config import *

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Obtains the contents of a requested file from the working directory as a string, truncating to 10,000 characters if the contents are longer",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path that leads to the file the function will read from, with path relative to the working directory",
                },
                "required": ["file_path"],
            },
        },
    },
}

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        absolute_path = os.path.abspath(working_directory)
        full_path = os.path.normpath(os.path.join(absolute_path, file_path))

        if not os.path.commonpath([absolute_path, full_path]) == absolute_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        elif not os.path.isfile(full_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        else:
            with open(full_path, "r") as f:
                file_content_string = f.read(MAX_CHARS)

                # After reading the first MAX_CHARS...
                if f.read(1):
                    file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

                return file_content_string
    except Error as e:
        return f'Error: {e}'
