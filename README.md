# llm-demo

A small terminal program that sends a fixed prompt to an LLM (OpenAI `gpt-6-luna`, via LangChain) and prints the response.

## Install

You need [uv](https://docs.astral.sh/uv/). It installs Python 3.13 if you don't have it.

```sh
git clone https://github.com/natank/llm-demo.git
cd llm-demo
uv sync
cp .env.example .env
```

Then put your OpenAI API key after `OPENAI_API_KEY=` in `.env`. Git ignores that file.

## Run

```sh
uv run main.py
```

A non-blank `OPENAI_API_KEY` exported in your shell takes precedence over `.env`.

## Test

```sh
uv run pytest
```

The tests fake the model call, so they need no API key or network access.

## Documents

- [Spec](docs/spec.md)
- [Design](docs/design.md)
