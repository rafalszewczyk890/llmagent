import os
from google.genai import types

def get_files_info(working_directory, directory="."):

    absolute_path = os.path.abspath(working_directory)

    target_directory = os.path.normpath(os.path.join(absolute_path, directory))
    valid_target_dir = os.path.commonpath([absolute_path, target_directory]) == absolute_path
    valid_is_directory = os.path.isdir(target_directory)

    if not valid_target_dir:
       return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    if not valid_is_directory:
       return f'Error: "{directory}" is not a directory'

    try:
        contents_list = os.listdir(target_directory)

        text = ""

        for i in range(0, len(contents_list)):
            item_path = os.path.join(target_directory, contents_list[i])
            size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)
            if i < len(contents_list) - 1:
                text = text + "- " + contents_list[i] + ": file-size=" + str(size) + " bytes, is_dir=" + str(is_dir) + "\n"
            else:
                text = text + "- " + contents_list[i] + ": file-size=" + str(size) + " bytes, is_dir=" + str(is_dir)

        return text
    except:
        return "Error: error in handling os path functions"
    
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)