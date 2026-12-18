"""Tests for pig_cli.play."""

import pytest

from pig_cli.play import computer_wants_to_roll, is_hold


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
