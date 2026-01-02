import os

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