import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes given input to a desired file, overwriting anything already present in said file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path that leads to the file being written to, with path relative to the working directory. This property should be given first.",
                },
                "content": {
                    "type": "string",
                    "description": "Content that will be written to the specified file. This property should be given second.",
                },
                "required": ["file_path", "content"],
            },
        },
    },
}

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        absolute_path = os.path.abspath(working_directory)
        full_path = os.path.normpath(os.path.join(absolute_path, file_path))

        if not os.path.commonpath([absolute_path, full_path]) == absolute_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        elif os.path.isdir(full_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        else:
            os.makedirs(absolute_path, exist_ok=True)

            with open(full_path, "w") as f:
                f.write(content)
                return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Error as e:
        return f'Error: {e}'
