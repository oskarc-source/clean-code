"""Characterisation tests for pig_cli: they pin down what the game does today, bugs and all."""

import contextlib
import io

import pytest

from pig_cli.play import main


@pytest.fixture
def run(monkeypatch, capsys):
    """Run the game with the answers and dice until the answers run out; return the output."""

    def run_game(answers: list[str], dice: list[int]) -> str:
        monkeypatch.setattr("sys.stdin", io.StringIO("".join(f"{a}\n" for a in answers)))
        rolls = iter(dice)
        monkeypatch.setattr("random.randint", lambda a, b: next(rolls))
        monkeypatch.setattr("time.sleep", lambda seconds: None)
        with contextlib.suppress(EOFError):
            main()
        return capsys.readouterr().out

    return run_game


def test_you_roll_and_hold_then_the_computer_rolls_to_its_limit(run):
    output = run(["r", "r", "h"], [4, 5, 6, 6, 6, 4])

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You rolled a 4.\n"
        "Your turn total is 4. Roll or hold? [r/h] You rolled a 5.\n"
        "Your turn total is 9. Roll or hold? [r/h] You hold. Your score is 9.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 4.\n"
        "The computer holds. Its score is 22.\n"
        "You have 9, the computer 22.\n"
        "Your turn total is 0. Roll or hold? [r/h] "
    )


def test_you_lose_the_turn_total_when_rolling_a_one(run):
    output = run(["r", "r"], [5, 1, 1])

    assert "You have 0, the computer 0." in output


def test_computer_loses_the_turn_total_when_rolling_a_one(run):
    output = run(["h"], [5, 1])

    assert "The computer rolled a 1 and loses its turn total." in output
    assert "You have 0, the computer 0." in output


@pytest.mark.parametrize("answer", ["x", ""])
def test_any_answer_but_h_rolls(run, answer):
    output = run([answer, "h"], [5, 1])

    assert "You rolled a 5." in output
    assert "You have 5, the computer 0." in output


@pytest.mark.parametrize("answer", ["H", " h "])
def test_hold_accepts_uppercase_and_whitespace(run, answer):
    output = run([answer], [1])

    assert "You hold. Your score is 0." in output
    assert "The computer rolled a 1 and loses its turn total." in output


def test_you_win_the_game(run):
    output = run(
        ["r"] * 17 + ["h", "n"],
        [6] * 17,
    )

    assert "You win!" in output
    assert "Play again? [y/n] " in output
    assert "Bye!" in output


def test_the_computer_wins_the_game(run):
    output = run(
        ["h"] * 5 + ["y"],
        [6] * 17,
    )

    new_game_message = "Pig: the first to 100 wins. A 1 loses your turn total."

    assert "The computer holds. Its score is 102." in output
    assert "The computer wins." in output
    assert output.count(new_game_message) == 2


@pytest.mark.parametrize("answer", ["Y", "n", "x", "", " y "])
def test_any_answer_but_y_quits_the_game(run, answer):
    output = run(
        ["r"] * 17 + ["h", answer],
        [6] * 17,
    )

    assert "Bye!" in output
