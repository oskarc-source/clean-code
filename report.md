# My view on clean code: *a title of your own*

<!--
The template for your report in Assignment 3: copy it to report.md in the root of your repo and write there, never
in this file. Keep the headings. Replace each comment with your text.

You write the report as you go: most exercises end with a step "Your findings on ..." that tells you which chapter
to add a few lines to. Bullets are fine while you work; rewrite them into prose before you hand in.

Every claim about your own work needs evidence that only you have: a commit (its SHA, linked), a line of code, a
number you measured, a mistake you made. A general definition without an example of your own does not count.

doc/writing-the-report.md explains what each part should contain, and how it is graded.
-->

- **Name:** *Oskar Collijn*
- **Email:** *oskar.collijn0006@stud.hkr.se*
- **Education program:** *Datasystemutvecklingsprogrammet*
- **Group in Assignment 2:** *the group, and a link to its repo*
- **Video:** *link to your video, 5 to 7 minutes*

## 1 What I think clean code is, version 1
In my opinion clean code has a clear structure with variables and methods whose names are relevant and make their purpose easy to understand. I think that methods that are relevant to each other should be grouped together. If the programmer wants to add another method in an already existing file the method should be placed close to other methods with similar logic. Classes within the project should have clear responsibilities, and should only contain data or functionality that is the
responsibility of that class.

I think the code's testability also indicates clean code. Nested and duplicated code can make testing more difficult. Small changes to the code should not result in having to modify large portions of existing code. It should be possible to create and test objects without interfering with other parts of the program. Already existing classes should not require existing classes or methods to be modified.

Another important part of clean code, in my opinion, is it should be possible to add new functionality to the program without already existing functionality being destroyed. A new class or method should not require for existing classes or methods to be modified. The structure of the program should facilitate future development.

## 2 The project and its tools

<!--
How a Python project is set up in the course, and the tools that keep it in order: uv, poe, ruff, pytest, coverage.
Which helped you, which got in your way, and which would you keep in your next project?
-->

### What I did
I got introduced to many new tools to use when creating and working with a project. The only tools I had really worked with before, were Markdown and Git. But working with code analysis tools was fairly new. These were interesting to use because you could see direcly a response of the code written. When I wanted to investigate the codes complexity I used "uv run poe metrics". After seeing the result it gave a clear picture if the code needed improvement. Working with Mermaid was very useful, being able to see the changes directly saved a lot of time.

### An open question
When working with these new tools a question arose, Can automated code analysis tools really decide if the code is good?

First impression is, of course it does. You get a result directly if the code is easy too read for others, or if the tests are successful. But this data does not take into consideration of other important aspects. The code may be 100% in the test coverage, but is every test scenario thought of? There may be more factors that need to be tested which these programs do not account for. Does the code follow the business logic of the company and does it live up to the customers' expectations? 


### What I think now
I think these tools are great to use when working with a project, if you have tests that are compatlible with the source code these tools intantly react if something is not in order. I wanted to try the tools by making an error on purpose to see if it gave a negative result, which it did. Before the change the tests resulted 8/8 passed. After this, I changed the amount of dice that should be rolled from 5 to 6. As the test controlled the amount the tool reacted on this, by going to 7/8 passed tests ([`My first test`](https://github.com/oskarc-source/clean-code/commit/f8e87adf26f15d27525042044a7b73c8a10edf59)). Without this test pytest would be able to report all test to pass, even though the program would not be working as intented. So these tools cannot determine on their own business logic, costumers expectations and the code's overall context.

## 3 Unit tests

<!-- Writing tests: what to test, arrange-act-assert, fixtures, parametrize, coverage and what it does not show. -->

### What I did
I learned about unit tests, the purpose of FakeDie, fixtures and parametrizing. Unit tests were very interesting as they verify expected behavior from the game's logic, and give immediate feedback on what works. FakeDie was helpful as it removes the random numbers from the dice in the game, and instead sets predefined values to control the game's logic. This helps check that certain variables have the correct values as intended. Parametrizing helps reduce code duplication, and makes it possible to test many values using the same function. Using fixtures, I learned that they can reduce code duplication as we do not need to create a new PigGame manually in every test. The great thing about fixtures is that they create a new independent game for every test.
```python
@pytest.fixture
def game():
    """A two-player game with a low goal, so that a few rolls can win it."""
    return PigGame(["Ada", "Bo"], goal=20)
```
The code example above is found in [test_game.py](tests/pig/test_game.py).

### An open question
After working with this exercise I wondered: how do we know when we have written enough unit tests? 

When testing the PigGame we test it in several important scenarios that may result in bugs, if the game is not correctly implemented. But there are always more things that may occur that developers may not have thought of. These issues can be resolved when they are discovered but how do we know when developing whether we have written enough tests. In the last section of exercise 4, we added a test in which Ada scores exactly 20 points:

![PigGame coverage before the bug was discovered](img/pig-coverage-before.png)
*Figure: Coverage results from running `uv run poe coverage`
before discovering the bug in PigGame.*

```python
def test_a_score_exactly_at_the_goal_wins(game):
    game.die = FakeDie(6, 6, 4, 4)
    for _ in range(4):
        game.roll()

    game.hold()

    assert game.winner == "Ada"
```
The code example above is found in [test_game.py](tests/pig/test_game.py).

When running the new test, I received the following error:

```text
AssertionError: assert None == 'Ada'
```

Before the newly discovered bug this was the code used in [game.py](src/pig/game.py).
```python
    if self.scores[self.player] > self.goal:
```
This code checked whether the player's score was above the game's goal. The player would not win if the player's score was equal to the goal.
```python
    if self.scores[self.player] >= self.goal:
```
After discovering the bug, this small change to the code made it possible to win if the player's score is equal to or greater than the goal. When running the tests again it resulted in all 27 PigGame tests passed.

### What I think now
From this bug I concluded a small error in the game logic can result in incorrect program behavior. Even though we ran multiple tests it is important to test the core game logic. This exercise also taught me the importance of testing boundary values. The coverage report showed 100% coverage, but when we tested the boundary value of exactly 20 points, the new test failed. When creating unit tests I think that the core logic of the game should be prioritized. Critical functions or methods that have a major impact on the game should be tested thoroughly, while smaller methods with less important functions need to be tested but may require less extensive testing. I think it is a matter of balance, writing tests takes time and that is why a well-thought-out testing plan is essential.

## 4 TDD

<!-- Test-driven development: red, green, refactor, and what it did to your code and the way you worked. -->

### What I did
When working with TDD I learned how helpful Red-Green-Refactor is. I think it was interesting and instructive, that I gradually implemented tests and then added the functionality was way to move forward working with the code. However, as this was a new way for me to work as I am used to implementing the functionality first and then fix potential errors. But working more with this I appreciate the way of working as it builds the functionality of the game gradually. One big difference from working with this similar to Exercise 4, is that now I actually use the tools. Fixtures and parametrization were used during the development of the tests, which helped a lot with less duplicated code.

The test in my Red commit failed with: [IndexError: pop from empty list](https://github.com/oskarc-source/clean-code/commit/40fc535). The reason for this is that the player continued to roll even though the roll was 1.

The same test in my Green commit passed: [Green: play_turn stops on a one](https://github.com/oskarc-source/clean-code/commit/a822d0a) because of the change in [computer.py](src/pig/computer.py).
```python
    def play_turn(game, strategy):
    while strategy.wants_to_roll(game):
        roll = game.roll()

        if roll == 1:
            return

    game.hold()
``` 
Now `if roll == 1:` checks if the roll is 1, and if it rolled 1 it uses `return` to end the function and prevents `game.hold()` to be run.

### An open question
After working with TDD and writing the tests before the functionality, I wondered: How do you write tests first, if the customer is not certain of what fuctiontionality should be included in the program?

When developing the tests for the PigGame, we have a clear picture of how the game should work and what functionality is expected from it. This makes writing tests before implementing the development reasonable. But if we do not have specified requirements this approach can be more difficult. Writing a test where the expected behaivour is unknown is a risk of becoming a problem. If the costumer later wants to change the functionalty of the program, the tests written before may risk of becoming unrelevant and new tests need to be implemented. Even though these risks may occur, the approach may help the developer to discover obscurities in the customers requirments. If the developer develops small steps may make it easier to adapt to the new reqiurements.

### What I think now
I think that writing tests before implementing the functionality is a good way to approach projects and programs. Before working with TDD the requirements should be set, and if changed it should not lead to many old tests being useless. The whole programs reqiurements does not need to be as stricts, as things always change and people develop new ideas. But a programs functionality needs to be changed as little as it can, for this approach to be as effective as possible. I think that writing tests before the functionality is a safer way to approach as you think of the consequences before writing the function.

However, as I discovered in Exercise 04, a bug was discovered in the PigGame winning condition even though it resulted in 100% test coverage. This made me realise that the quality of the tests is what matters most. TDD gives me more confidence when developing a new functionality, because it provides continuous feedback from the tests as long as the tests are well designed. 

## 5 Code that is hard to test

<!--
Code that was not written to be tested: what made it hard (input, output, randomness, time, globals),
characterisation tests, seams, test doubles and monkeypatch.
-->

### What I did
At the beginning of the exercise, I noticed that the original code was very hard to test as it contained `input`, `print`, random dice rolls and global variables. `input()` was hard as it required manual input, `random.randint()` made it hard as it made dice rolls unpredictable. `print()` made it harder to control the result and the global variable `scores` created dependence between the functions.

Before refactoring the production code, I wrote characterisation tests to study the program's existing behaviour. The test: [test_computer_loses_the_turn_total_when_rolling_a_one()](tests/pig_cli/test_characterisation.py). Found in commit: [Characterisation tests of the terminal game, through main()](https://github.com/oskarc-source/clean-code/commit/95cf987):

```python
    def test_computer_loses_the_turn_total_when_rolling_a_one(run):
        output = run(["h"], [5, 1])

        assert "The computer rolled a 1 and loses its turn total." in output
        assert "You have 0, the computer 0." in output
```
Here the function `run()` uses monkeypatch, to control the player's answers and the dice rolls. It also uses capsys to catch the output. This made it possible to test the original code without having to change it.

After writing the characterisation tests, I started refactoring the production code to improve its testability. First, I extracted the decisions into pure functions such as `is_hold()` and `computer_wants_to_roll()`. Then I used Dependency Injection to control the dice rolls, input and output. The global variable `scores` was a problem for the testability, so I removed it and passed `score` as a parameter and returned it from the function instead. After that I wrote new tests without monkeypatch and capsys. The test:  [test_rolling_a_one_loses_the_turn_total()](tests/pig_cli/test_play.py) was created after the refactoring.

```python
def test_rolling_a_one_loses_the_turn_total():
    said = []

    score = human_turn(10, roll=dice(5, 1), ask=answers("r", "r"), say=said.append)

    assert score == 10
    assert said == ["You rolled a 5.", "You rolled a 1 and lose your turn total."]
```
Here `dice()` and `answers()` work as stubs and provide values to the function. `said.append` works as a spy that collects the output. As the function is provided with predetermined values we can now compare the score to the function's return value. I also collect the output in a list called `said`, which allows me to check whether the output is correct. With this implementation, I no longer need to use monkeypatch or capsys in my unit tests.

![Coverage after refactoring the terminal game](img/pig-cli-coverage-after.png)

*Figure: Coverage results from running `uv run poe coverage`*

Before refactoring the production code, I had achieved 100% coverage with 14 characterisation tests. After refactoring, I had created 19 additional tests while maintaining 100% coverage. So even though the coverage did not increase it became easier to isolate the functions and therefore easier to test their behaviour, output and returned values.

### An open question
After refactoring the production code and writing new unit tests, I started wondering whether: Characterisation tests should be kept after refactoring when the code is covered by new unit tests?

Characterisation tests help test the game as a whole, and can help cover parts of code that unit tests may miss. As these tests were written first we now have tested that the programs existing logic is behaving as expected. This can help preserve the existing game logic. Although there are benefits to keeping characterisation tests, it may also lead to multiple tests checking the same behaviour, which can be unnecessarily time-consuming. Writing more tests also increases the amount of maintenance required. They are sensitive to small changes, a small typo in a test of output leads to a failed test even though the game's logic is still working. A good example of this is step 6 of Exercise 6, where removing the word `a` from a dice roll message caused one of the 14 tests to fail.

### What I think now
After completing this exercise, I believe that characterisation tests should be kept if they provide real value. When writing unit tests, it is important to consider what is already being tested to avoid unnecessary tests and save time. If the characterisation leads to a cleaner and more reliable test, there is no need to spend time implementing a unit test that tests the same behaviour. I think it is important to find a balance. In my opinion, there should be a balance between maintainability and reliability. If tests focus entirely on reliability, they may become time-consuming to maintain. However, insufficient attention to reliability may allow logic errors and bugs to go undetected. Reflecting on my own exercise, the unit tests alone achieved 77% coverage, but together with the characterisation tests the coverage went to 100%. This shows that my characterisation tests still provide value, as they cover parts of my code that the unit tests miss.

## 6 Clean code

<!-- Names, functions, structure, smells and refactorings: the code you made cleaner, and the rules you broke. -->

### What I did
From the beginning I investigated the code for Pizzeria and tried to understand its logic, what the variable names represented and what the purpose of the numbers was. Before beginning the refactoring I documented the Code Smells, and then had a wide picture of how it worked and what needed to be changed. After running the program by `uv run python -m pizzeria` I understood that it worked and what the output looked like. I worked step by step trying to solve the identified issues, by testing and committing every small refactoring. When refactoring I tried to always remember its purpose, which is to change the internal code structure, without changing its observable behaviour.

One of the most important refactorings was in my opinion the variable changes. Before refactoring the code in `receipt.py` had a lot of Mysterious Names which needed to be resolved. In commit: [Refactor: Rename Variable, the one-letter names in receipt()](https://github.com/oskarc-source/clean-code/commit/26a7eb8): I used Rename Variable to refactor the one-letter variables into meaningful and understandable names, which helped readability of the program. 

Another important refactor was splitting up the responsibilities into different functions, as the method `receipt()` in `receipt.py` was a Long function with way too many responsibilities. The commit: [Refactor: Extract Function, calculate extras price](https://github.com/oskarc-source/clean-code/commit/7bfdbc7): shows how I used Extract Function to create the function [calculate_pizza_extras()](src/pizzeria/receipt.py) that created a responsibility within only this function. This helped achieve Single Responsibility Principle (SRP), readability and Separation of Concerns, now the function can be used in `receipt()` while the calculation logic remains in a separate function. 

One last important refactor was the implementation of constant values. Before the refactoring, the code contained Magic Numbers, which was a problem because these hardcoded values did not clearly communicate their purpose. The commit: [Refactor: Replace Magic Literal, the delivery fee and free delivery limit](https://github.com/oskarc-source/clean-code/commit/804f484): shows that I used Replace Magic Literal to declare constant values to `DELIVERY_FEE` and `FREE_DELIVERY_FROM` and then assign their values to them. With these implemented I can now use them in multiple functions and methods without having to repeat numbers who are poorly documented. Clear names lead to better understanding of the program, and makes it easier to change already existing code if the delivery fee might change.

The refactoring resulted in 19 small commits, two new tests were implemented increasing its total to 26 tests instead of 24. The original tests remained unchanged, and with the newly created tests all still passed. The refactoring lead to an improved internal structure.

The changes can be seen by comparing the 07-before and 07-after tags. [Comparison before and after refactoring](https://github.com/oskarc-source/clean-code/compare/07-before...07-after).

### An open question
When refactoring in Exercise 7 using Extract Functions I split the function `receipt()` into several smaller functions, but there was a balance of what responsibility the function `receipt()` should still have. This made me question: When should a developer stop refactoring?

Refactoring a function with too many responsibilities into smaller functions can improve adherence to SRP, as each function has a clear responsibility. It leads to better readability, and is easier to maintain. Separated responsibilities makes it easier to locate and write potential changes in the code. These benefits became clear to me after refactoring the program in Exercise 7.

Despite these positive factors, there are still things to keep in mind when refactoring. If you create too many small functions, it can instead lead to decreasing the readability. The developer needs to navigate between different functions to be able to understand simple logic. The creation of many functions may be time consuming and can introduce new bugs. These factors came to mind when refactoring the Pizzeria program, I found it hard to know when the refactoring was not needed anymore and found it easy to leave out all code that was not the `receipt()` functions responsibility. One clear example of this found in [receipt()](src/pizzeria/receipt.py):
```python
if student and total > 0:
    discount = total * STUDENT_DISCOUNT
    lines.append(line("Student discount", -discount))
    total = total - discount
```
Here I wondered if the discount given to a student should have its own function where it is calculated. I concluded with not creating a function for this as it would only complicate a code that is easily understandable, as this could lead to Overengineering. Implementing a function to this example would not, in my opinion, increase the readability of the program as it already is clear in the code what it does. 

### What I think now
After working with Exercise 7, I have realised that refactoring is not only about removing Code Smells, but also about understanding when a change actually improves the quality of the code. The importance is not how many lines of code the program is, as fewer lines do not automatically mean better code. This is also an example from this Exercise as the original code was fewer lines than the final code, but with much more quality. The purpose of refactoring is to improve a program's internal structure without changing the observable behaviour. It gives a clear structure to the program, and saves time when needing to modify the code. When refactoring you need to take into consideration of when its actually needed. Too much refactoring may lead to Overengineering and as shown in the code example above, small clear lines of code could risk of decreasing the readability instead. The tests are very important when refactoring, as they control that the program's tested behaviour remains unchanged. A refactoring without well-designed tests could risk with unwanted behaviour.

I would stop refactoring when the code is understandable and has clear responsibilities, when further changes do not result in any significant improvement, or when the cost and risk exceed the expected benefit.


## 7 Metrics

<!-- The numbers from ruff, radon, complexipy and coverage: what they showed, and what they did not. -->

### What I did
I began measuring the Pizzeria code before and after the refactoring. After looking at the measurments collected in [07-before.txt](metrics/07-before.txt) and [07-after.txt](metrics/07-after.txt) I put together the results in the table found in [07.md](metrics/07.md) and investigated the differences found between the two versions. Here, I found that the Maintainability Index decreased from 58.05 in 07-before to 51.16 in the 07-after version, even though the code had been improved. This made me question how the metrics are actually calculated, and helped me realize that these numbers should be used as a guiding tool rather than a definitive measure of code quality.


After I was done investigating I ran the three experiments given from Exercise 8. These experiments gave me a clear picture of its limits. In experiment one, after changing the variable `total` to `t` and then running `measure` it resulted with no difference at all. Even though the readability had decreased for a human trying to understand it, the measurments did not account for this.

In experiment 2, I removed the `assert` from the tests by the command `sed -i 's/^\( *\)assert /\1/' tests/pizzeria/test_receipt.py` and it resulted with still all 26 tests passed and 100% coverage in `receipt.py`.

The last experiment, was making Ruff more strict in its controls. By running the command `uv run ruff check --select ALL --statistics src/pizzeria` Ruff was given more rules to follow and it resulted with 31 errors.

![Ruff warning results.](img/pizzeria_ruff_strict_warning.png)

*Figure: Ruff warnings, resulted with 31 found errors.*

### An open question
After recieving the results from the 07-after and realizing that the Maintainability Index was worse than before, I wondered: What should developers look at when quality metrics send mixed signals?

In my opinion, when metrics contradict each other, developers should look beyond the individual results and consider yourself what the metric actually measure and how readable the code is in practise. For example, in experiment 1 the variable change gave the same Cognitive Complexity result even though it was harder for humans to read. Comparing the Cognitive Complexity and the Cyclomatic Complexity from before and after gaves me a clear picture that the refactoring worked as this is what the tools actually measure. But as Maintainability Index was lower it is important to understand what this measurment actually covers. Even though it was lower in result it covers different factors compared to other measurements, such as how many lines of code or comments written in the program. So when creating more functions and adding more lines of code, together with removing comments may have been the reason for the result. 

I think that you should not blindly trust the numbers these measurements give in results, as they may not give an accurate representation of the programs code. As mentioned before in the experiments, it is also easy to manipulate these tests. Which is another reason to use these measurements as a guide togehter with you own reflections.

The measurements are however a great tool to use when developing, as they give continuous feedback on your code and what may be needed to be improved. They can also be used as a tool of balance if two developers do not agree however the code is easily read or not, where the results may be used in the discussion of its readability. In case of the developer missing problems, the measurements may be a good tool to use to locate the problem.

### What I think now
After working with Exercise 8, I now have a better understanding of how the metrics actually work. This insight has changed my opinion of how I interpret their results from them. The experiments were incredibly interesting and made me realize that the numbers shown in the results are not everything. In the future, I will use them as a guide but not as the sole basis for decisions as they may not represent the whole picture. When working with the measurements I think it is important to look at what each metric actually measures. A lower score for one metric may not necessarily mean lower code quality. 

## 8 Teamwork in Assignment 2

<!--
What you saw of your own and your group's work: what was hard or a challenge, in the code and between you, and a
part of your own work you are pleased with. From your diary and the group's history.
-->

## 9 My own refactoring

<!--
A small refactoring of your own, in this repo: the code before, the tests you put around it first, the steps, and
the code after, measured before and after. Link the commits, and the tags before and after.
-->

### 1. Hard-to-test code
| Problem | Location | Current testing workaround | Possible seam |
| --- | --- | --- | --- |
| `Global variables` | `load()` (line 20), `ask()` (line 45), `play()` (line 85) | Reset global variables before each test using a `fixture` or `monkeypatch`. | Replace global variables with parameters and return values. |
| `input()` | `ask()` line (54, 63, 65), `play()` line (94, 99), `main()` line (138) | Use `monkeypatch` to simulate user input. | Dependency Injection – Inject an input function. |
| `print()`  | `ask()` line(46, 47, 48, 52, 62, 78, 81), `play()` line (91, 92, 93, 98, 107, 109, 110, 112, 114, 116, 118, 120, 121, 124, 125), `main()` line (139) | Use `capsys` to verify output. | Dependency Injection – Inject an output function. |
| `random`  | `ask()` line (50, 59), `play()` line (101) | Use `monkeypatch` to control `random.shuffle()` and `random.sample()`. | Dependency Injection – Inject a random generator. |
| `time.time()`  | `ask()` line (53, 66), `play()` line (103, 106) | Use `monkeypatch` to return predictable values. | Dependency Injection – inject a clock function. |
| `date.today()`  | `save()` line (36) | Use `monkeypatch` to return predictable values. | Dependency Injection – inject a date function. |
| `JSON file management`  | `load()` line (22), `get_hs()` line (30), `save()` line (40) | Use `fixture` and `monkeypatch` to handle the filemanagment. | Replace the hardcoded file path with a function parameter and return the file content when reading. |

### 2. Code Smells
| Code Smell | Location | Description | Possible refactoring |
| --- | --- | --- | --- |
| Long Function | `ask()` line (44-81), `play()` line (84-125) | Functions with too many responsibilities. | Extract Function |
| Duplicated Code | `ask()` line (51-52, 61-62) | Code with the same functionality being repeated. | Extract Function |
| Magic Numbers | Throughout `quiz.py`, mainly in `ask()` and `play()`. | Hardcoded numbers without explanation. | Replace Magic Literal  |
| Mysterious Name | Throughout `quiz.py`, all functions except `main()`. | Unclear variable names, hard to understand without knowing the logic. | Rename Variable |
| Global State | `load()` (line 20), `ask()` (line 45), `play()` (line 85) | The functions share global variables like score and streak, making tests unpredictable unless they are reset before each test. | Replace with parameters and return values |
| Dead Code | `old_bonus` (line 128-132) | Code that is never used in the program. | Remove Dead Code |

### 3. Baseline measurements
| Measure | a3-before | a3-after |
|---|---:|---:|
| Functions | 7 | - |
| Highest cyclomatic complexity (function) | 13 (`play()` and `ask()`) | - |
| Average cyclomatic complexity | 5 | - |
| Highest cognitive complexity (function) | 15 (`ask()`) | - |
| Maintainability index, `quiz.py` | 44.56 | - |
| Lines of code (SLOC), `quiz.py` | 117 | - |
| Number of quiz tests | 0 | - |
| Test coverage | N/A | - |
| Ruff warnings | 0 | - |
*Table: measurment results from running command, `measure > metrics/a3-before.txt 2>&1`*
Results from table collected from: [a3-before.txt](metrics/a3-before.txt).

Before any changes or refactoring were made to the original code, reached in tag: [a3-before](https://github.com/oskarc-source/clean-code/releases/tag/a3-before), baseline measurments were made to check the current codes quality, complexity and test coverage. These values can be used as a reference to later be able to verify whenether the refactoring actually made any measured differences.

Tools used were Radon to be able to measure Cyclomatic complexity, SLOC (count lines of code), measure maintainabilty. Complexipy to measure, Cognitive complexity. Ruff was used to decect linting violations. Another tool was pytest used to run automated tests and pytest-cov to measure the test coverage.

The reason why Test coverage in the table in a3-before resulted with N/A is because no tests ran the quiz code which meant that it could not capture any coverage data.

### 4. Characterisation tests
The purpose of these tests were to create and run them before the refactoring begins. This to be able to investigate how the program actually works right now. The purpose of refactoring is to improve the internal structure without changing its behaviour. Even though bugs were discovered during the tests it is important to not directly fix these without implementing the tests first. Refactoring before may lead to more bugs, or change functionality that other parts of the program may rely on.

To be able to test the quiz the fixture `play()` was used, which simulates a complete quiz round by giving predefined values. `pytest` fixtures were used, such as `monkeypatch` to replace `sys.stdin` with `io.StringIO`, control random such as `random.shuffle` to get predictable results and to control `time.time()` to make the calculation of the points predictable. `tmp_path` was also used to create an isolated, temporary directory so that reading and writing to the file `highscores.json` could be tested without risking the actual file. `capsys` was used to capture all output from `print()` which is then returned in function `play()` and be verified in the tests.

The first test played a round in the category `python` with 5 correct answers, which were verified by `assert`. The outputs from the quiz were verified, by controlling the selected output in the steps of the quiz. The test also verified that data such as the players name, score and category was correcly saved in the `highscores.json` file. To be able to tell if the tests actually worked a small change was made in the original code, where the bonus points were increased from `5` to `6`. The test immediately failed, which proved that the test discovered the change of the bonus points. After restoring the bonus points back to its original code, the test resulted with 70% coverage in `quiz.py`.

![Quiz coverage after the first characterisation test](img/quiz-coverage-first-test.png)
*Figure: Quiz coverage after the first characterisation test.*


## 10 The whole quiz

<!--
For grade 4 and 5: the rest of the quiz after chapter 9, under test and refactored, both bugs fixed test first,
measured before and after. If you aim for grade 3, write "Not done." here.
-->

## 11 What I think clean code is, version 2

<!--
Written last. What you think clean code is now, set next to version 1: what changed, what did not, and why. Point to
the chapters that changed your mind.
-->

## 12 References

<!-- The sources you refer to in the text: at least one from the course and one from outside it. -->
