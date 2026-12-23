from types import SimpleNamespace

import pytest

import main


@pytest.fixture
def calls(monkeypatch):
    """Replace ChatOpenAI with a fake and record what it was given."""
    calls = []

    class FakeChatOpenAI:
        def __init__(self, **kwargs):
            self.kwargs = kwargs

        def invoke(self, prompt):
            calls.append({**self.kwargs, "prompt": prompt})
            return SimpleNamespace(text="fake response")

    monkeypatch.setattr(main, "ChatOpenAI", FakeChatOpenAI)
    return calls


@pytest.fixture
def env_file(monkeypatch, tmp_path):
    """Isolate each test from the real shell key and .env file."""
    path = tmp_path / ".env"
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.setattr(main, "ENV_FILE", path)
    return path


def test_sends_prompt_with_env_file_key_and_prints_response(calls, env_file, capsys):
    env_file.write_text("OPENAI_API_KEY=file-key\n")

    main.main()

    assert calls == [
        {
            "model": "gpt-6-luna",
            "api_key": "file-key",
            "prompt": "What are the best practices for using AI today?",
        }
    ]
    assert capsys.readouterr().out == "fake response\n"


@pytest.mark.parametrize(
    ("shell_value", "expected_key"),
    [("shell-key", "shell-key"), ("", "file-key"), ("   ", "file-key")],
)
def test_shell_key_wins_unless_blank(
    calls, env_file, monkeypatch, shell_value, expected_key
):
    env_file.write_text("OPENAI_API_KEY=file-key\n")
    monkeypatch.setenv("OPENAI_API_KEY", shell_value)

    main.main()

    assert calls[0]["api_key"] == expected_key


@pytest.mark.parametrize(
    "contents",
    [None, "", "OPENAI_API_KEY=\n", "OPENAI_API_KEY='   '\n", "OPENAI_API_KEY\n"],
    ids=["no-file", "empty-file", "empty-value", "whitespace-value", "no-value"],
)
def test_missing_key_gives_one_line_error(calls, env_file, capsys, contents):
    if contents is not None:
        env_file.write_text(contents)

    with pytest.raises(SystemExit) as exit_info:
        main.main()

    # Python prints a string exit code to stderr and exits with status 1.
    assert exit_info.value.code == main.MISSING_KEY_ERROR
    assert "OPENAI_API_KEY" in main.MISSING_KEY_ERROR
    assert "\n" not in main.MISSING_KEY_ERROR
    assert capsys.readouterr().out == ""
    assert calls == []
