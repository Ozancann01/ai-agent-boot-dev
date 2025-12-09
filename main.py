import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

if api_key is None:
    raise RuntimeError("API key not found")


def main():
    parser = argparse.ArgumentParser(description="Chatbot")

    parser.add_argument("prompt", type=str, help="User prompt")
    args = parser.parse_args()

    response: types.GenerateContentResponse = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=args.prompt,
    )
    usage = response.usage_metadata
    if usage is None:
        raise RuntimeError("Usage metadata not found")

    print("Prompt tokens:", usage.prompt_token_count)
    print("Response tokens:", usage.candidates_token_count)

    print("Response:", response.text)


if __name__ == "__main__":
    main()
