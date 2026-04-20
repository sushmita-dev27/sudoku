# Sudoku — Command Line Game

A command-line Sudoku game written in Python. The program generates a new puzzle each time, lets you fill in numbers, ask for hints, check for rule violations, and detects when you have completed the puzzle correctly.

---

## Design

I approached this by breaking the problem into small, focused classes — each with a single responsibility. Rather than building one large script, I separated the code into layers:

- **Models** — `Cell` and `SudokuGrid` hold the data. A `Cell` knows its value and whether it was pre-filled by the game. `SudokuGrid` holds all 81 cells and the solution separately.

- **Services** — each service does one thing:
  - `PuzzleGenerator` builds a valid solution using backtracking, then removes cells to leave 30 pre-filled numbers
  - `GridValidator` checks rows, columns, and 3x3 subgrids for duplicate numbers
  - `HintProvider` finds the first empty cell and returns the correct value from the solution
  - `CommandParser` converts raw user input like `A3 4` or `hint` into a typed command object

- **Display** — `GridDisplay` renders the board to the terminal in the format shown in the spec

- **GameEngine** — wires everything together and runs the game loop. All dependencies are injected so each component can be tested independently.

I wrote tests alongside each class, verifying behaviour before moving on to the next component. No external libraries were used to solve the Sudoku logic — only `pytest` for testing and `random` from the Python standard library for puzzle generation.

---

## Assumptions

- The puzzle always starts with exactly 30 pre-filled cells as stated in the spec.
- Pre-filled cells cannot be modified or cleared by the user.
- The `check` command reports the first violation found — it does not list all violations at once.
- The `hint` command reveals the correct value for the first empty cell found (scanning left to right, top to bottom). It does not fill the cell automatically — the user still needs to enter the move.
- Placing a number does not instantly validate the board. The user must type `check` to see violations. This matches the behaviour shown in the spec examples.
- The game only ends when the grid is both completely filled and has no rule violations.
- Column and row input is case-insensitive — `a3 4` and `A3 4` both work.

---

## Environment

- **OS:** Windows, macOS, or Linux
- **Python:** 3.9 or higher
- **Dependency manager:** Poetry

---

## How to Run

### 1. Install Python
Make sure Python 3.9 or higher is installed:
```
python --version
```

### 2. Install Poetry
```
pip install poetry
```

### 3. Install dependencies
From the project root folder:
```
poetry install
```

### 4. Run the game
```
poetry run python main.py
```

---

## How to Run Tests

```
poetry run pytest -v
```

This runs all unit tests across models, services, and game logic.

---

## How to Play

Once the game starts you will see a 9x9 grid with 30 numbers filled in. Empty cells are shown as `_`.

| Command | What it does |
|---|---|
| `A3 4` | Place number 4 in row A, column 3 |
| `C5 clear` | Clear the cell at row C, column 5 |
| `hint` | Reveal the correct number for one empty cell |
| `check` | Check the board for any rule violations |
| `quit` | Exit the game |

The game ends when all cells are filled correctly with no violations.

---

## Project Structure

```
Sudoku/
├── src/
│   ├── models/
│   │   ├── cell.py
│   │   └── sudoku_grid.py
│   ├── services/
│   │   ├── puzzle_generator.py
│   │   ├── grid_validator.py
│   │   ├── hint_provider.py
│   │   └── command_parser.py
│   ├── display/
│   │   └── grid_display.py
│   └── game_engine.py
├── tests/
│   ├── test_cell.py
│   ├── test_sudoku_grid.py
│   ├── test_grid_validator.py
│   ├── test_command_parser.py
│   ├── test_hint_provider.py
│   └── test_puzzle_generator.py
├── main.py
├── pyproject.toml
└── README.md
```
