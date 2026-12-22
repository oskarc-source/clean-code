"""Characterisation tests for the quiz: they pin down what the game does today, bugs and all."""

import contextlib
import io
import json

import pytest

from quiz.quiz import main


@pytest.fixture
def play(monkeypatch, capsys, tmp_path):
    """Return a function that plays the quiz with the answers, and returns the output."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("random.shuffle", lambda items: None)
    monkeypatch.setattr("random.sample", lambda items, k: items[:k])
    ticks = iter(range(0, 10_000, 2))
    monkeypatch.setattr("time.time", lambda: next(ticks))

    def run(*answers: str) -> str:
        monkeypatch.setattr("sys.stdin", io.StringIO("".join(f"{a}\n" for a in answers)))
        with contextlib.suppress(EOFError):
            main()
        return capsys.readouterr().out

    return run


def test_play_python_all_answers(play, tmp_path):
    input = [
        "Anna",
        "python",
        "B",
        "A",
        "D",
        "C",
        "B",
        "n",
    ]
    out = play(*input)

    assert "Anna, you got 5 of 5 right (100 %) in 22 seconds." in out
    assert "Right! 35 points (2.0 seconds)." in out
    assert "Your score: 140" in out
    assert "Perfect! You are the quiz master." in out

    highscores_file = tmp_path / "highscores.json"
    with open(highscores_file, encoding="utf-8") as file:
        highscores = json.load(file)

    assert len(highscores) == 1
    assert highscores[0]["name"] == "Anna"
    assert highscores[0]["score"] == 140
    assert highscores[0]["category"] == "python"
