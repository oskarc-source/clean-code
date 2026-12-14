# The dice example

## What it does

The dice rolls 5 random dice values. These values then are added together, finally the program prints out the rolls of the dice and the total.

The following classes are implemented in [dice.py](src/dice/dice.py) and then run in [__main__.py](src/dice/__main__.py):

- `Hand`: Hand is responsible for the number of dice rolled and caluclates the total value of the dice.
- `Die`: Die is responsible for the number of sides the dice have, and the roll.

## The code
In class Die, the method roll() is used. Roll simulates a dice roll by randomly generating a value between 1 and the number of sides on the dice. It stores and returns the value.

```python
def roll(self) -> int:
    """Roll the die and return the value, 1 to sides."""
    self.value = self._rng.randint(1, self.sides)
    return self.value
```

## Measurements
| Method | Cyclomatic complexity (Radon CC) | Cognitive complexity (Complexipy) |
|------------|----------------------:|---------------------:|
| `Die.__init__()`  |                     3 |                    2 |
| `Die.roll()`  |                     1 |                    0 |
| `Hand.__init__()`  |                     3 |                    1 |
| `Hand.roll()`  |                     2 |                    0 |
| `Hand.total()`  |                     3 |                    1 |

To measure the complexity I ran the command `uv run poe metrics`

Cyclomatic Complexity (Radon): Counts the independent execution paths in the code, for example, if statements, for loops, and while loops.

Cognitive Complexity (Complexipy): Estimates how difficult the code is for a human to read and understand, for example deeply nested if statements.


## Test coverage
![Test coverage results for dice.py](img/coverage.png)

*Figure 1. Test coverage dice.py*

The figure shows that 19 statements were covered during testing, and that no statements lacked test coverage. This, however, does not mean that the code has no faults.

## Diagrams

### Flowchart

```mermaid
flowchart TD
    A(["main()"]) --> B["Create a Hand object"] --> C["Rolling the dice by calling hand.roll() and storing the values"] --> D[/"Print out the rolls and total value using hand.total()"/] --> E(["End"])
```
### Class diagram

```mermaid
classDiagram
    class Die {
        +int sides
        -random.Random _rng
        +int/None value
        +__init__() None
        +roll() int
    }

    class Hand {
        +list~Die~ dice
        +__init__() None
        +roll() list~int~
        +total() int
    }

    Hand "1" *-- "0..*" Die
```
