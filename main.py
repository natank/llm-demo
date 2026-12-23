"""Send a fixed prompt to an LLM and print the response."""

import os
import sys
from pathlib import Path

from dotenv import dotenv_values
from langchain_openai import ChatOpenAI

PROMPT = "What are the best practices for using AI today?"
MODEL = "gpt-6-luna"
ENV_FILE = Path(__file__).with_name(".env")
MISSING_KEY_ERROR = (
    "Error: OPENAI_API_KEY is missing or empty. "
    "Set it in .env or export it in your shell."
)


def main() -> None:
    # A non-blank shell value wins over the one in .env.
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if not key:
        key = (dotenv_values(ENV_FILE).get("OPENAI_API_KEY") or "").strip()
    if not key:
        sys.exit(MISSING_KEY_ERROR)

    response = ChatOpenAI(model=MODEL, api_key=key).invoke(PROMPT)
    print(response.text)


if __name__ == "__main__":
    main()
