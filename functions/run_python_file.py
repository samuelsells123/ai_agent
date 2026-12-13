import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs the function for a given file with optional input, with any STDOUT and STDERR being returned in a string",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path that leads to the file in which the function that will be run resides. Path relative to the working directory",
                },
                "args": {
                    "type": "list of strings or None",
                    "description": "Optional list of inputs to execute the function with. Giving no args or None will lead to this function not using any arguments when executed",
                },
                "required": ["file_path"],
            },
        },
    },
}

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        absolute_path = os.path.abspath(working_directory)
        full_path = os.path.normpath(os.path.join(absolute_path, file_path))

        if not os.path.commonpath([absolute_path, full_path]) == absolute_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        elif not os.path.isfile(full_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        elif not full_path[-3:] == '.py':
            return f'Error: "{file_path}" is not a Python file'
        else:
            command = ["python", full_path]
            if not args == None:
                command.extend(args)
            complete_process = subprocess.run(command, cwd=absolute_path, capture_output=True, text=True, timeout=30)

            output_string = ""

            if not complete_process.returncode == 0:
                output_string += "Process exited with code " + str(complete_process.returncode) + "\n"

            has_stdout = not len(complete_process.stdout) == 0
            has_stderr = not len(complete_process.stderr) == 0

            if not has_stdout and not has_stderr:
                output_string += "No output produced" + "\n"
            else:
                if has_stdout:
                    output_string += "STDOUT: " + complete_process.stdout + "\n"
                if has_stderr:
                    output_string += "STDERR: " + complete_process.stderr + "\n"

            return output_string[:-1]
    except Error as e:
        return f"Error: executing Python file: {e}"
