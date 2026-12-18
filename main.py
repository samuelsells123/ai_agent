import os
import argparse
import json

from dotenv import load_dotenv
from openai import OpenAI, BadRequestError
from prompts import *
from call_function import *

def call_model(args, messages, client):
    try:
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            tools=available_functions,
        )
    except BadRequestError as e:
        print(f"API request failed: {e}")
        return True

    if response.usage is None:
        raise RuntimeError("response.usage is None")

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")

    message = response.choices[0].message
    messages.append(message)

    #print(message.content)

    if not message.tool_calls:
        print(message.content)
        return True
    else:
        for tool_call in message.tool_calls:
            function_args = json.loads(tool_call.function.arguments or "{}")
            #print(f"Calling function: {tool_call.function.name}({function_args})")
            result_message = call_function(tool_call, args.verbose)

            content = result_message.get('content')

            if content == None or len(content) == 0:
                raise Exception('content returned in result_message is empty')

            if args.verbose:
                print(f"-> {result_message['content']}")

            messages.append(result_message)

    return False

def main():
    #print("Hello from ai-agent!")
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    max_loops = 20

    for i in range(max_loops):
        print("it # " + str(i))
        print(messages)

        if(call_model(args, messages, client)):
            print("Received response that model is finished. BREAKing loop.")
            break

        if i == max_loops-1:
            print("Max loops reached without OpenAI producing a final result")
            sys.exit(1)

if __name__ == "__main__":
    main()
