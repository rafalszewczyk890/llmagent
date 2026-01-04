import os
import sys
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from call_function import available_functions, call_function
from prompts import system_prompt

def main(): 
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

    config_object = types.GenerateContentConfig(system_instruction=system_prompt,tools=[available_functions])    

    conversation_history = []

    # starting the loop
    for i in range(20):

        response = client.models.generate_content(
            model="gemini-2.5-flash", 
            contents=messages,
            config=config_object,
            )
        
        if response.candidates is not None:
            for candidate in response.candidates:
                messages.append(candidate.content)
        
        if args.verbose:
            print("User prompt: " + str(args.user_prompt))
            if response.usage_metadata is not None:
                print("Prompt tokens: " + str(response.usage_metadata.prompt_token_count))
                print("Response tokens: " + str(response.usage_metadata.candidates_token_count))
            else:
                raise RuntimeError("failed API request")
            
        results = []
        
        if response.function_calls is not None:
            for function_call in response.function_calls:
                #print(f"Calling function: {function_call.name}({function_call.args})")
                function_call_result = call_function(function_call)
                function_result_parts = function_call_result.parts

                if len(function_result_parts) < 1:
                    raise Exception("Function call results parts len = 0")
                else:
                    if function_result_parts[0].function_response is None:
                        raise Exception("Function call response is None")
                    else:
                        if function_result_parts[0].function_response.response is None:
                            raise Exception("Function call response.response is None")
                        else:
                            results.append(function_result_parts[0])
                            messages.append(types.Content(role="user", parts=results))

                            if args.verbose:
                                print(f"-> {function_result_parts[0].function_response.response}")

                            

        else:
            print(response.text)
            return
        
    print("Error: API reached maximum iterations without solving the issue")
    sys.exit(1)


if __name__ == "__main__":
    main()