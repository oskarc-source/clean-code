"""Tests for pig.computer: a computer player for Pig, built test first."""

# The test list. Tick off each item as it turns green, [ ] to [x]:

# HoldAt
# [x] 1. HoldAt(20) rolls when the turn total is 0
# [x] 2. HoldAt(20) holds when the turn total is 20
# [x] 3. HoldAt(20) rolls when the turn total is 19, and holds at 25
# [x] 4. the limit is 20 by default
# [x] 5. the limit can be chosen: HoldAt(10) holds at 10
# [x] 6. holds below the limit when holding wins the game: score 95, turn total 5, goal 100
# [x] 7. rolls when holding is one short of winning: score 95, turn total 4

# play_turn
# [x] 8. rolls until the strategy holds, then holds: dice 6, 6, 6, 4 give 22, and it is Bo's turn
# [x] 9. stops on a 1: dice 5, 1 give a score of 0, and it is Bo's turn
# [x] 10. returns the values it rolled: dice 6, 6, 6, 4 return [6, 6, 6, 4]
# [ ] 11. can win the game: score 95, a 6, and Ada has won
# [ ] 12. two computer players play a whole game to the end

import pytest

from pig.computer import HoldAt, play_turn
from pig.game import PigGame


@pytest.fixture
def game():
    """A two-player game with the default goal of 100."""
    return PigGame(["Ada", "Bo"])


@pytest.fixture
def strategy():
    """A strategy fixture of HoldAt(20)"""
    return HoldAt(20)


@pytest.mark.parametrize(
    ("turn_total", "expected"),
    [
        (19, True),
        (25, False),
        (20, False),
        (0, True),
    ],
)
def test_hold_at_20_around_the_limit(game, turn_total, expected, strategy):
    game.turn_total = turn_total

    assert strategy.wants_to_roll(game) == expected


def test_hold_at_has_a_default_limit_of_20():
    strategy = HoldAt()

    assert strategy.limit == 20


def test_hold_at_10_holds_when_the_turn_total_is_10(game):
    strategy = HoldAt(10)
    game.turn_total = 10

    assert not strategy.wants_to_roll(game)


def test_hold_at_holds_when_holding_wins_the_game(game, strategy):
    game.scores[game.player] = 95
    game.turn_total = 5

    assert not strategy.wants_to_roll(game)


def test_hold_at_rolls_when_one_point_short_of_winning(game, strategy):
    game.scores[game.player] = 95
    game.turn_total = 4

    assert strategy.wants_to_roll(game)


def test_play_turn_rolls_until_the_limit_then_holds(game, fake_die, strategy):
    game.die = fake_die(6, 6, 6, 4)

    play_turn(game, strategy)

    assert game.scores["Ada"] == 22
    assert game.player == "Bo"


def test_play_turn_stops_on_a_one(game, fake_die, strategy):
    game.die = fake_die(5, 1)

    play_turn(game, strategy)

    assert game.scores["Ada"] == 0
    assert game.player == "Bo"


def test_play_turn_returns_the_rolled_values(game, fake_die, strategy):
    game.die = fake_die(6, 6, 6, 4)
    expected_rolls = [6, 6, 6, 4]
    actual_rolls = play_turn(game, strategy)

    assert actual_rolls == expected_rolls


def test_play_turn_can_win_the_game(game, fake_die, strategy):
    game.scores["Ada"] = 95
    game.die = fake_die(6)
    play_turn(game, strategy)

    assert game.winner == "Ada"


def test_a_game_between_two_computer_players_ends():
    game = PigGame(["Ada", "Bo"])
    players = {"Ada": HoldAt(20), "Bo": HoldAt(25)}

    while not game.is_over():
        play_turn(game, players[game.player])

    assert game.scores[game.winner] >= 100
