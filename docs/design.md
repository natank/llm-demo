# Design

## Requirements
[spec.md](spec.md) is the source of truth. In short:

1. `uv run main.py` sends "What are the best practices for using AI today?" to OpenAI `gpt-6-luna` through LangChain and prints the response. It takes no input.
2. The key is `OPENAI_API_KEY`, from the shell or else from `.env`.
3. A missing, empty or whitespace-only key prints one line on stderr naming `OPENAI_API_KEY` and exits non-zero, with no traceback.

Other errors (bad key, no network, no model access) are out of scope and surface as Python tracebacks.

## Technical design

### Files
| File | Purpose |
|---|---|
| `main.py` | The whole app |
| `test_main.py` | pytest tests |
| `pyproject.toml`, `uv.lock`, `.python-version` | Python 3.13 and dependencies |
| `.env.example` | `OPENAI_API_KEY=` with no value |
| `README.md` | Install and run instructions |

### Dependencies
- Runtime: `langchain-openai`, `python-dotenv`
- Development: `pytest`

`langchain-openai` brings in `langchain-core`. The full `langchain` package is not needed for a single model call.

### Flow
1. **Find the key.** Use `OPENAI_API_KEY` from the environment if it has a non-blank value, otherwise the value in `.env`. Strip surrounding whitespace.
2. **Check it.** If nothing is left, write the error to stderr and exit with code 1.
3. **Call the model.** `ChatOpenAI(model="gpt-6-luna", api_key=key).invoke(PROMPT)`
4. **Print** the response's `.text`.

### Decisions
- **`.env` location:** read from the folder that holds `main.py`, so the result does not depend on where the command is run and no `.env` in a parent folder is picked up.
- **Reading `.env`:** use `dotenv_values`, which returns the values without changing the process environment.
- **Blank shell value:** an exported but blank `OPENAI_API_KEY` does not count as a key, so `.env` is used.
- **Structure:** one `main()` function and two constants, the prompt and the model name. No classes or config layer.

### Error message
```
Error: OPENAI_API_KEY is missing or empty. Set it in .env or export it in your shell.
```

## Tests
`ChatOpenAI` is replaced with a fake, so no test needs a real key or network access. Each test clears `OPENAI_API_KEY` from the environment and points the app at a temporary `.env`, so your real one is never read.

| Case | Expected |
|---|---|
| Key in `.env` | Fake receives that key, `gpt-6-luna` and the prompt; response is printed |
| Key in the shell and in `.env` | Shell key is used |
| Blank shell value, key in `.env` | `.env` key is used |
| No `.env`, no shell value | One-line error, exit code 1, model not called |
| Empty value in `.env` | Same error |
| Whitespace-only value | Same error |

## Implementation plan
**Gate 4**, on branch `feature/app`:
1. Add `pyproject.toml` and `.python-version`, then add the dependencies with uv.
2. Write the tests, then `main.py` until they pass.
3. Add `.env.example` and the README install and run instructions.
4. Run `uv run pytest`, and run the app without a key to check the error. Commit.

**Gate 5:** you put your key in `.env`, run `uv run main.py` and confirm the response. This is the first real API call, so it also confirms your account can use `gpt-6-luna`.

**Gate 6:** push `feature/app` and open a pull request.

**Gate 7:** you merge it on GitHub.
