"""Tests for pig.game."""

import pytest

from pig.game import PigGame


@pytest.fixture
def game():
    """A two-player game with a low goal, so that a few rolls can win it."""
    return PigGame(["Ada", "Bo"], goal=20)


def test_the_first_player_starts(game):
    assert game.player == "Ada"


def test_the_scores_start_at_zero(game):
    assert game.scores == {"Ada": 0, "Bo": 0}


def test_a_new_game_is_not_over(game):
    assert not game.is_over()


def test_the_goal_is_100_when_none_is_given():
    pig_game = PigGame(["Ada", "Bo"])
    assert pig_game.goal == 100


class FakeDie:
    """A stand-in for dice.Die whose rolls are given in advance."""

    def __init__(self, *values: int) -> None:
        self.values = list(values)

    def roll(self) -> int:
        return self.values.pop(0)


@pytest.mark.parametrize("value", [2, 3, 4, 5, 6])
def test_a_roll_from_2_to_6_adds_to_the_turn_total(game, value):
    game.die = FakeDie(value)

    game.roll()

    assert game.turn_total == value


@pytest.mark.parametrize(
    ("rolls", "turn_total"),
    [
        ([4], 4),
        ([5, 3], 8),
        ([6, 6, 6], 18),
        ([2, 2, 2, 2, 2, 2], 12),
    ],
)
def test_rolls_add_up_to_the_turn_total(game, rolls, turn_total):
    game.die = FakeDie(*rolls)

    for _ in rolls:
        game.roll()

    assert game.turn_total == turn_total


def test_a_1_loses_the_turn_total_and_passes_the_turn(game):
    game.die = FakeDie(5, 1)
    game.roll()

    game.roll()

    assert game.turn_total == 0
    assert game.player == "Bo"


def test_a_hold_adds_the_turn_total_to_the_score(game):
    game.die = FakeDie(5)
    game.roll()

    game.hold()

    assert game.scores == {"Ada": 5, "Bo": 0}


def test_a_hold_without_any_roll_passes_the_turn(game):
    game.hold()

    assert game.scores == {"Ada": 0, "Bo": 0}
    assert game.player == "Bo"


@pytest.mark.parametrize("count", [2, 3, 4])
def test_the_turn_goes_round_to_the_first_player_again(count):
    players = []

    for i in range(count):
        players.append(f"Player {i + 1}")

    game = PigGame(players)

    for _ in range(count):
        game.hold()

    assert game.player == "Player 1"


def test_pig_needs_at_least_two_players():
    with pytest.raises(ValueError, match="at least 2 players"):
        PigGame(["Ada"])


def test_pig_needs_at_least_two_players_also_with_none():
    with pytest.raises(ValueError, match="at least 2 players"):
        PigGame([])


def test_the_players_need_different_names():
    with pytest.raises(ValueError, match="need different names"):
        PigGame(["Ada", "Ada"])


def test_the_goal_must_be_at_least_1():
    with pytest.raises(ValueError, match="must be at least 1"):
        PigGame(["Ada", "Bo"], goal=0)


def test_a_goal_of_1_is_allowed():
    pig_game = PigGame(["Ada", "Bo"], goal=1)
    assert pig_game.goal == 1


def test_no_roll_after_the_game_is_over(game):
    game.die = FakeDie(6, 6, 6, 6)

    for _ in range(4):
        game.roll()

    game.hold()

    with pytest.raises(RuntimeError, match="the game is over"):
        game.roll()


def test_no_hold_after_the_game_is_over(game):
    game.die = FakeDie(6, 6, 6, 6)

    for _ in range(4):
        game.roll()

    game.hold()

    with pytest.raises(RuntimeError, match="the game is over"):
        game.hold()


def test_a_score_exactly_at_the_goal_wins(game):
    game.die = FakeDie(6, 6, 4, 4)
    for _ in range(4):
        game.roll()

    game.hold()

    assert game.winner == "Ada"
