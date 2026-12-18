"""Tests for pig_cli.play."""

import pytest

from pig_cli.play import computer_turn, computer_wants_to_roll, human_turn, is_hold, play


@pytest.mark.parametrize(
    "answer, expected",
    [
        ("h", True),
        ("H", True),
        (" h", True),
        ("r", False),
        ("x", False),
        ("", False),
    ],
)
def test_is_hold(answer, expected):
    assert is_hold(answer) == expected


@pytest.mark.parametrize(
    "score, turn_total, expected",
    [
        (0, 0, True),
        (0, 19, True),
        (0, 20, False),
        (0, 21, False),
        (95, 4, True),
        (95, 5, False),
        (95, 6, False),
    ],
)
def test_computer_wants_to_roll(score, turn_total, expected):
    assert computer_wants_to_roll(score, turn_total) == expected


def answers(*replies):
    """A stand-in for input that gives the replies, in order, whatever it is asked."""
    queue = list(replies)
    return lambda prompt: queue.pop(0)


def dice(*values):
    queue = list(values)

    return lambda: queue.pop(0)


def test_your_rolls_add_up_and_a_hold_adds_them_to_your_score():
    said = []

    score = human_turn(10, roll=dice(4, 5), ask=answers("r", "r", "h"), say=said.append)

    assert score == 19
    assert said == ["You rolled a 4.", "You rolled a 5.", "You hold. Your score is 19."]


def test_rolling_a_one_loses_the_turn_total():
    said = []

    score = human_turn(10, roll=dice(5, 1), ask=answers("r", "r"), say=said.append)

    assert score == 10
    assert said == ["You rolled a 5.", "You rolled a 1 and lose your turn total."]


def test_computer_holds_at_its_limit():
    said = []

    score = computer_turn(10, roll=dice(6, 6, 6, 4), pause=0, say=said.append)

    assert score == 32
    assert said == [
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 4.",
        "The computer holds. Its score is 32.",
    ]


def test_computer_holds_when_reaching_the_goal():
    said = []

    score = computer_turn(95, roll=dice(5), pause=0, say=said.append)

    assert score == 100
    assert said == [
        "The computer rolled a 5.",
        "The computer holds. Its score is 100.",
    ]


def test_computer_loses_turn_total_when_rolling_a_one():
    said = []

    score = computer_turn(30, roll=dice(6, 5, 1), pause=0, say=said.append)

    assert score == 30
    assert said == [
        "The computer rolled a 6.",
        "The computer rolled a 5.",
        "The computer rolled a 1 and loses its turn total.",
    ]


def test_play_returns_you_when_the_player_wins():
    said = []
    winner = play(
        roll=dice(*([6] * 17)), ask=answers(*(["r"] * 17) + ["h"]), pause=0, say=said.append
    )

    assert winner == "you"
    assert "You win!" in said
