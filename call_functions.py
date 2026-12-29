from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file_content, write_file
from collections.abc import Callable
import json

available_functions = [
    schema_get_files_info,
    schema_get_file_content,
    schema_run_python_file,
    schema_write_file_content,
]


def call_function(tool_call, verbose: bool = False) -> dict:
    print()
    print(f"CALL_FUNCTION - tool_call: {tool_call}")
    #function_name = tool_call.name
    #function_name = json.loads(tool_call.function.name or "{}")
    function_name = tool_call.function.name or "unknown_function"
    function_args = json.loads(tool_call.function.arguments or "{}")
    print(f"CALL_FUNCTION - function_name: {function_name}")
    print(f"CALL_FUNCTION - function_args: {function_args}")
    if verbose:
        print(f" - Calling function: {function_name}({function_args})")
        ##print(**function_args)
    else:
        print(f" - Calling function: {function_name}")

    function_map: dict[str, Callable[..., str]] = {
        "get_file_content": get_file_content,
        "get_files_info": get_files_info,
        "run_python_file": run_python_file,
        "write_file_content": write_file,
    }

    function_args["working_directory"] = "."
    result = function_map[function_name](**function_args)

    return {
       "role": "tool",
        "tool_call_id": tool_call.id,
        "content": result,
    }
