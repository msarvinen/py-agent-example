import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "working_directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        # validate that the path to the directory is inside the working_directory
        full_directory_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(full_directory_path, directory))
        #print(target_dir)
        # Will be True or False
        valid_target_dir = os.path.commonpath([full_directory_path, target_dir]) == full_directory_path
        #print(valid_target_dir)
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            #return f'Error: "{directory}" is not a directory'
            return f'Error: "{directory}" is not a directory'

        # Path verified, now iterate through the files and print like:
        # - README.md: file_size=1032 bytes, is_dir=False
        # - src: file_size=128 bytes, is_dir=True
        # - package.json: file_size=1234 bytes, is_dir=False
        list_of_content = os.listdir(target_dir)
        for item in list_of_content:
            print(f"- {item}: file_size={os.path.getsize("/".join((target_dir,item)))} bytes, is_dir={os.path.isdir("/".join((target_dir,item)))}")
        return f'Success: "{directory}" is within the working directory'
    except Exception as e:
        return f"Error: {e}"
'''
if __name__ == "__main__":
    # allowed
    print(get_files_info("calculator", "../calculator"))
    # not allowed
    #print(get_files_info("calculator", "../../boot"))
    # not allowed
    #print(get_files_info("calculator", "main.py"))
'''
