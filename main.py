import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import get_files_info

load_dotenv()

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")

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

    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=messages
    )

    print(response.text)

    if verbose:
        print(f"Prompt Tokens : {response.usage_metadata.prompt_token_count}")
        print(f"Response Tokens : {response.usage_metadata.candidates_token_count}")

# main()

print(get_files_info("calculator", "pkg"))