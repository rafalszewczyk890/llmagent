import os
from google.genai import types

def write_file(working_directory, file_path, content):

    try:

        absolute_path = os.path.abspath(working_directory)

        target_file = os.path.normpath(os.path.join(absolute_path, file_path))
        target_directory = os.path.dirname(target_file)
        valid_target_file = os.path.commonpath([absolute_path, target_file]) == absolute_path
        valid_is_directory = os.path.isdir(file_path)

        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if valid_is_directory:
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        os.makedirs(target_directory, exist_ok=True)
        print("dirs made")

        with open(target_file, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f'Error: {e}'
    

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes to a file specified in the file_path parameter the value stored in the content parameter",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to the file that you should write the content to",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content that will be inserted into the file specified in the file_path parameter"
            )
        },
        required=["file_path", "content"]
    ),
)