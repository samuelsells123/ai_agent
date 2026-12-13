import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        absolute_path = os.path.abspath(working_directory)
        full_path = os.path.normpath(os.path.join(absolute_path, directory))
        valid_target_dir = os.path.commonpath([absolute_path, full_path]) == absolute_path

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory\n'
        elif not os.path.isdir(full_path):
            return f'Error: "{directory}" is not a directory\n'
        else:
            for item in os.listdir(full_path):
                item_path = os.path.join(full_path, item)
                file_size = os.path.getsize(item_path)
                is_dir = os.path.isdir(item_path)
                print(f'- {item}: file_size={file_size} bytes, is_dir={is_dir}')

            return f'Success: "{directory}" is within the working directory\n'
    except Error as e:
        return f'Error: {e}'
