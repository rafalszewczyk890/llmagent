import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types


def main():
    
    """parser = argparse.ArgumentParser(description="Directory")
    parser.add_argument("directory", type=str, help="Directory")
    args = parser.parse_args()
    argslist = args.directory.split(" ")

    print(get_files_info.get_files_info(argslist[0], argslist[1]))"""

    
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()


    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError
    
    client = genai.Client(api_key=api_key)

        
    # messages part
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    response = client.models.generate_content(
        model="gemini-2.5-flash", 
        contents=messages
        )
    
    if args.verbose:
        print("User prompt: " + str(args.user_prompt))
        if response.usage_metadata is not None:
            print("Prompt tokens: " + str(response.usage_metadata.prompt_token_count))
            print("Response tokens: " + str(response.usage_metadata.candidates_token_count))
        else:
            raise RuntimeError("failed API request")
    
    print(response.text)


if __name__ == "__main__":
    main()