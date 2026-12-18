"""Pig in the terminal, you against the computer.

Written the quick way: it works, it has no tests, and it is hard to test.
"""

import random
import time
from collections.abc import Callable

GOAL = 100
COMPUTER_HOLDS_AT = 20


def is_hold(answer: str) -> bool:
    """True if the answer means hold: h, in either case. Any other answer rolls."""
    return answer.strip().lower() == "h"


def roll_die() -> int:
    """Returns a random int, between number 1 - 6"""
    return random.randint(1, 6)


def computer_wants_to_roll(score: int, turn_total: int) -> bool:
    """Returns a boolean value, by checking if the computer wants to roll again.
    If the computers turn total is less than the holding value, and the score
    added with the turn total is less than the goal of the game the computer
    will roll again.
    """
    return turn_total < COMPUTER_HOLDS_AT and score + turn_total < GOAL


def human_turn(
    score: int,
    roll: Callable[[], int] = roll_die,
    say: Callable[[str], None] = print,
    ask: Callable[[str], str] = input,
) -> int:
    """Handles a players turn using injected functions for dice rolling, input, output
    and finally returns the players points."""

    turn_total = 0

    while True:
        answer = ask(f"Your turn total is {turn_total}. Roll or hold? [r/h] ")
        if is_hold(answer):
            score += turn_total
            say(f"You hold. Your score is {score}.")
            return score
        value = roll()

        if value == 1:
            say("You rolled a 1 and lose your turn total.")
            return score
        turn_total += value
        say(f"You rolled a {value}.")


def computer_turn(
    score: int,
    roll: Callable[[], int] = roll_die,
    pause: float = 0.5,
    say: Callable[[str], None] = print,
) -> int:
    """Handles the game between the player and computer using injected functions for dice rolling,
    input and output. It handles both the points for the player and the computer. Finally it
    returns the winner when the player or the computer reaches the goal."""

    turn_total = 0

    while computer_wants_to_roll(score, turn_total):
        time.sleep(pause)  # so that you can follow what the computer does
        value = roll()

        if value == 1:
            say("The computer rolled a 1 and loses its turn total.")
            return score
        turn_total += value
        say(f"The computer rolled a {value}.")

    score += turn_total
    say(f"The computer holds. Its score is {score}.")
    return score


def play(
    roll: Callable[[], int] = roll_die,
    pause: float = 0.5,
    say: Callable[[str], None] = print,
    ask: Callable[[str], str] = input,
) -> str:
    """Handles the computers turn using injected functions for dice rolling and output.
    The computer keeps rolling until it rolls 1 or holds. Finally it returns the computers
    points."""

    scores = {"you": 0, "computer": 0}
    say(f"Pig: the first to {GOAL} wins. A 1 loses your turn total.")

    while True:
        scores["you"] = human_turn(scores["you"], roll, say, ask)

        if scores["you"] >= GOAL:
            say("You win!")
            return "you"
        scores["computer"] = computer_turn(scores["computer"], roll, pause, say)

        if scores["computer"] >= GOAL:
            say("The computer wins.")
            return "computer"
        say(f"You have {scores['you']}, the computer {scores['computer']}.")


def main():
    while True:
        play()

        if input("Play again? [y/n] ") != "y":
            print("Bye!")
            return
