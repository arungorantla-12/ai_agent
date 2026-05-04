import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types

from prompts import system_prompt
from call_function import available_functions, call_function


def main():
    load_dotenv()

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("API Key not found")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str)
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for _ in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
                temperature=0,
            ),
        )

        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        function_calls = response.function_calls
        function_responses = []

        if function_calls:
            for function_call in function_calls:
                function_call_result = call_function(
                    function_call, verbose=args.verbose
                )

                if not function_call_result.parts:
                    raise Exception("Empty tool response")

                tool_part = function_call_result.parts[0]

                if not tool_part.function_response:
                    raise Exception("Missing function_response")

                if tool_part.function_response.response is None:
                    raise Exception("Missing function result")

                function_responses.append(tool_part)

                if args.verbose:
                    print(f"-> {tool_part.function_response.response}")

            messages.append(types.Content(role="user", parts=function_responses))

            continue

        print("Final response:")
        print(response.text)
        return

    print("Error: Max iterations reached without final answer")
    exit(1)


if __name__ == "__main__":
    main()
