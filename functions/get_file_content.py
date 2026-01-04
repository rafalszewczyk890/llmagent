import os
from config import CHARACTER_LIMIT
from google.genai import types

def get_file_content(working_directory, file_path):

    try:

        absolute_path = os.path.abspath(working_directory)

        target_file = os.path.normpath(os.path.join(absolute_path, file_path))
        valid_target_file = os.path.commonpath([absolute_path, target_file]) == absolute_path
        valid_is_file = os.path.isfile(target_file)

        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not valid_is_file:
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        file = open(target_file)
        text = file.read(CHARACTER_LIMIT)

        if file.read(1):
            text += f'[...File "{file_path}" truncated at {CHARACTER_LIMIT} characters]'

        return text

    except Exception as e:
        
        return f"Error: {e}"
    

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the text content of the file specified in the file_path parameter",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file where the file to be read is located",
            ),
        },
        required=["file_path"]
    ),
)