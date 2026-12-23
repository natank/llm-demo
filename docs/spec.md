# Spec

This program sends a fixed, hardcoded prompt to an LLM and displays the response.

Prompt: "What are the best practices for using AI today?"

## Design constraints
- Python 3.13, managed with uv
- LangChain
- Runs in the terminal, takes no input
- OpenAI API, model gpt-6-luna
- API key in a .env file that git ignores, in the variable OPENAI_API_KEY
- A committed .env.example lists OPENAI_API_KEY with an empty value
- A key already exported in the shell also counts, and takes precedence over .env
- Run with `uv run main.py`
- Tests use pytest, run with `uv run pytest`, with the model call faked

## Acceptance criteria
- Running the app connects with the API key, sends the prompt and prints the response
- A missing or empty key gives a clear error: a one-line message on stderr that names OPENAI_API_KEY, a non-zero exit code and no traceback
- A missing .env file (with no key in the shell) and a whitespace-only value both count as missing

## Definition of done
- A README explains how to install and run the app
- Work is committed on a feature branch and merged to main after I accept it

## Out of scope
- Error handling beyond a missing key
- Retries, timeouts, streaming, logging
- User input, prompt templates, chat history
- Coverage targets

Keep it minimal: main.py stays short enough to read on one screen.

## Workflow
Do one gate at a time, then stop and wait for me.

Gate 1: Review this spec and tell me if any requirements are missing.
Gate 2: I give you an empty GitHub repo. Commit the spec, a first README and a .gitignore, and push main.
Gate 3: Write one short document, docs/design.md, with the requirements, technical design and implementation plan. Commit it to main and push when I approve it. Write the document only: no installs, no code, no experiments.
Gate 4: On a feature branch, build the app with tests for what it does, and add the install and run instructions to the README. Tests must not need a real API key.
Gate 5: Hand the app to me to validate.
Gate 6: Push the branch and open a pull request.
Gate 7: Merge the pull request. I do this on GitHub.
