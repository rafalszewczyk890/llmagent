import os
import subprocess

def run_python_file(working_directory, file_path, args=None):
    try:
        absolute_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(absolute_path, file_path))
        valid_target_file = os.path.commonpath([absolute_path, target_file]) == absolute_path
        valid_is_file = os.path.isfile(target_file)
        valid_is_python = file_path.endswith(".py")

        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not valid_is_file:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not valid_is_python:
            f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]
        if len(args) > 0:
            command.extend(args)

        completed_process = subprocess.run(command, timeout=30, check=True, capture_output=True)
    except:
        return