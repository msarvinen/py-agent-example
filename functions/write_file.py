import os

schema_write_file_content = {
    "type": "function",
    "function": {
        "name": "write_file_content",
        "description": "Write a file content",
        "parameters": {
            "type": "object",
            "properties": {
                "working_directory": {
                    "type": "string",
                    "description": "Path to the file relative to the working directory (default is the working directory itself)",
                },
                "file_name": {
                    "type": "string",
                    "description": "Name of the file to be written",
                },
                "content": {
                    "type": "string",
                    "description": "Content to be written to the file",
                },
            },
            "required": ["working_directory", "file_name", "content"],
        },
    },
}

def write_file(working_directory: str, file_name: str, content: str) -> str:
    # validate that the file_path inside the working_directory
    full_directory_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(full_directory_path, file_name))
    print(f"absolute working directory is: {target_dir}")
    # Will be True or False
    valid_target_dir = os.path.commonpath([full_directory_path, target_dir]) == full_directory_path
    print(f"valid target directory is: {valid_target_dir}")
    if not valid_target_dir:
        return f'Error: Cannot write to "{file_name}" as it is outside the permitted working directory'
    if os.path.isdir(file_name):
        return f'Error: Cannot write to "{file_name}" as it is a directory'
    
    os.makedirs(os.path.split(target_dir)[0], exist_ok=True)
    
    try:
        with open(target_dir,"w") as f:
            f.write(content)
            f.flush()
            return f'Successfully wrote to "{target_dir}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"


'''
if __name__ == "__main__":
    #print(write_file("/home/ms/playground/boot/functions", "../calculator", "miau"))
    print(write_file("./", "directory/file.txt", "miau"))
'''