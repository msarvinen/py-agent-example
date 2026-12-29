import os

MAX_CHARS = 10_000

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Read file contents",
        "parameters": {
            "type": "object",
            "properties": {
                "working_directory": {
                    "type": "string",
                    "description": "Path to the file relative to the working directory (default is the working directory itself)",
                },
                "file_name": {
                    "type": "string",
                    "description": "Name of the file",
                },
            },
            "required": ["working_directory", "file_name"],
        },
    },
}

def get_file_content(working_directory: str, file_name: str) -> str:
    '''
    Tips
    os.path.abspath(): Get an absolute path from a relative path
    os.path.join(): Join two paths together safely (handles slashes)
    os.path.normpath(): Normalize a path (handles things like ..)
    os.path.commonpath(): Get the common sub-path shared by multiple paths
    os.path.isfile(): Check if a path points to an existing regular file
    open(): Open a file for reading or writing
    .read(): Read a text file to a string, optionally specifying a maximum number of characters
    '''
    try:
        full_directory_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(full_directory_path, file_name))
        print(target_file)
        # Will be True or False
        valid_target_dir = os.path.commonpath([full_directory_path, target_file]) == full_directory_path
        if not valid_target_dir:
            return f'Error: Cannot read "{file_name}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{target_file}"'
        with open(target_file,"r") as filu:
            content = filu.read(MAX_CHARS)
            print(content)
            # After reading the first MAX_CHARS...
            if filu.read(1):
                content += f'[...File "{target_file}" truncated at {MAX_CHARS} characters]'
            return content
    except Exception as e:
        return f'Error: {e}'

if __name__ == "__main__":
    print(get_file_content("calculator", "lorem.txt"))