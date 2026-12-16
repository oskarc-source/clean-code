"""Computer players for Pig."""

from pig.game import PigGame


class HoldAt:
    """A computer strategy that holds at a given limit or when holding wins."""

    def __init__(self, limit: int = 20) -> None:
        """Set the turn total limit."""
        self.limit = limit

    def wants_to_roll(self, game: PigGame) -> bool:
        """Determines whether the player should roll.
        The player stops rolling when the turn total limit is reached
        or when the player wins by holding."""
        reached_the_limit = game.turn_total >= self.limit
        holding_wins = game.scores[game.player] + game.turn_total >= game.goal
        return not (reached_the_limit or holding_wins)


def play_turn(game, strategy):
    list_of_rolls = []

    while strategy.wants_to_roll(game):
        roll = game.roll()
        list_of_rolls.append(roll)

        if roll == 1:
            return list_of_rolls

    game.hold()
    return list_of_rolls
