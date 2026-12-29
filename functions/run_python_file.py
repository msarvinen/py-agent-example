import os
import sys
import subprocess

from click import command
#from rich import inspect

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Run a python file",
        "parameters": {
            "type": "object",
            "properties": {
                #"file_path": {
                "working_directory": {
                    "type": "string",
                    "description": "Path to the python file relative to the working directory (default is the working directory itself)",
                },
                "file_name": {
                    "type": "string",
                    "description": "Name of the python file",
                },
            },
            "required": ["working_directory", "file_name"],
        },
    },
}

def run_python_file(
    working_directory: str, file_name: str, args: list[str] | None = None
) -> str:
       # validate that the file_path inside the working_directory
        full_directory_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(full_directory_path, file_name))
        print(f"absolute working directory is: {target_dir}")
        # Will be True or False
        valid_target_dir = os.path.commonpath([full_directory_path, target_dir]) == full_directory_path
        print(f"valid target directory is: {valid_target_dir}")
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_name}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: "{file_name}" does not exist or is not a regular file'
        if target_dir.split('.')[-1] != "py":
            return f'Error: "{file_name}" is not a Python file'
        else:
            #print(f"{file_path} is python file")
            pass

        try:
            command = ["python3", target_dir]
            #command = [sys.executable, target_dir]
            if args:    
                command.extend(args)
            print(f"command: {target_dir}")

            import inspect
            print(inspect.getfile(run_python_file))

            complete = subprocess.run(command, capture_output=True, text=True, timeout=30)
            output = ""

            if complete.returncode != 0:
                output += f"Process exited with code {complete.returncode}\n"

            if not complete.stdout and not complete.stderr:
                output += "No output produced"
            else:
                output += f"STDOUT:\n{complete.stdout}\n"
                output += f"STDERR:\n{complete.stderr}"


            print(f"output from {file_name}: {output}")
            return output
        except Exception as e:
            return f"Error: executing Python file: {e}"
             

            
'''
if __name__ == "__main__":
    #print(write_file("/home/ms/playground/boot/functions", "../calculator", "miau"))
    arguments = sys.argv[0:]
    if sys.argv != None:
        print(f"arguments: {arguments}")
        #run_python_file("./", "hello.py", arguments)
        print(run_python_file("./", "hello.py", arguments))
    else:
        print("NO ARGUMENTS")

              
'''