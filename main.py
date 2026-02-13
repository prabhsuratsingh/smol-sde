import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types


from core.config import MAX_ITERS
from functions.get_files_info import SCHEMA_GET_FILES_INFO
from functions.get_file_content import SCHEMA_GET_FILE_CONTENT
from functions.run_python_file import SCHEMA_RUN_PYTHON_FILE
from functions.write_file import SCHEMA_WRITE_FILE
from call_function import call_function

load_dotenv()

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")

SYSTEM_PROMPT = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read the content of a file
- Write to a file (create or update)
- Run a Python file with optional arguments

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

def main():
    client = genai.Client(api_key=GEMINI_API_KEY)

    if len(sys.argv) < 2:
        print("Please enter a prompt!")
        sys.exit(1)

    verbose = False
    if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
        verbose = True
    
    prompt = sys.argv[1]
    messages = [
        types.Content(
            role="user",
            parts=[types.Part(text=prompt)]
        ),
    ]

    available_functions = types.Tool(
        function_declarations=[
            SCHEMA_GET_FILES_INFO,
            SCHEMA_GET_FILE_CONTENT,
            SCHEMA_RUN_PYTHON_FILE,
            SCHEMA_WRITE_FILE
        ],
    )

    CONFIG=types.GenerateContentConfig(
        tools=[available_functions], system_instruction=SYSTEM_PROMPT
    )

    for i in range(0, MAX_ITERS):
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=messages,
            config=CONFIG
        )

        if verbose:
            print(f"Prompt Tokens : {response.usage_metadata.prompt_token_count}")
            print(f"Response Tokens : {response.usage_metadata.candidates_token_count}")

        if response.candidates:
            for candidate in response.candidates:
                if candidate.content is None:
                    continue
                messages.append(candidate.content)

        if response.function_calls:
            for function_call in response.function_calls:
                # print(f"Calling function: {function_call.name}({function_call.args})")
                result = call_function(function_call, verbose)
                messages.append(result)
        else:
            print(response.text)
            return


main()