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
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]
        if args is not None:
            command.extend(args)

        completed_process = subprocess.run(command, timeout=30, text=True, capture_output=True)

        output_string = ""

        if  completed_process.returncode != 0:
            output_string += f"Process exited with code {completed_process.returncode} \n"
            return output_string
        
        if len(completed_process.stdout) < 1 and len(completed_process.stderr) < 1:
            output_string += f"No output produced \n"
        else:
            output_string += f"STDOUT: {completed_process.stdout} \n"
            output_string += f"STDERR: {completed_process.stderr} \n"

        return output_string

    except Exception as e:
        return f"Error: executing Python file: {e}"