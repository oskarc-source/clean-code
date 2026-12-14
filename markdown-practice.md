# The dice example

## What it does
The dice rolls 5 random dicevalues. These value then are added together, finally the program prints out the rolls of the dice and the total.

In dice.py the classes Hand and Die are implemented, Hand is responsible for the total amount of the dices rolled and Die is responsible for the amount of sides the dice have, and the roll.

## The code
In class Die, the metod roll() is used. Roll simulates a dicethrow by randomly generate a value between 1 and the amount of sides on the dice. Stores it and returnes the value.

## Measurements
| Method | Cyclomatic complexity (Radon CC) | Cognitive complexity (Complexipy) |
|------------|----------------------:|---------------------:|
| `Die.__init__()`  |                     3 |                    2 |
| `Die.roll()`  |                     1 |                    0 |
| `Hand.__init__()`  |                     3 |                    1 |
| `Hand.roll()`  |                     2 |                    0 |
| `Hand.total()`  |                     3 |                    1 |

## Test coverage
![Alt text](img/coverage.png)
*Figure 1. Test coverage dice.py*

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
