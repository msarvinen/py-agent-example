import argparse
import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_functions import available_functions, call_function

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

def main():
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
        
    ]
    #{"role": "assistant", "content": "Hello! How can I assist you today?"},
    #tools_clled = []
    i = 0
    #messages.append({"role": "assistant", "content": "Hello! How can I assist you today?"})

    for i in range(20):
        #print("Hello from bootdev-ai-agent!")
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
            temperature=0,
        )

        #response = json.loads(response)
        message = response.choices[0].message
        messages.append(message)

        print(f"response: {response}")

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")
        print(f"Response: {response.choices[0].message.content}")

        if message.tool_calls:
            print(f"tools_call: {message.tool_calls}")
            for tool_call in message.tool_calls:
                function_args = json.loads(tool_call.function.arguments or "{}")
                print(f"MAIN - Calling function: {tool_call.function.name}({function_args})")
                print(f"MAIN - index: {tool_call.index}")
                result_message = call_function(tool_call, verbose=args.verbose)
                messages.append(result_message)
        else:
            print("No tool calls detected in the response.")
            break

    if i == 19:
        print("Maximum iterations reached. Exiting the loop.")
    else:
        print("Conversation Reached a conclusion. Exiting the loop.")

if __name__ == "__main__":
    main()
