from src.models.sudoku_grid import SudokuGrid
from src.services.puzzle_generator import PuzzleGenerator
from src.services.grid_validator import GridValidator
from src.services.hint_provider import HintProvider
from src.services.command_parser import CommandParser, CommandType
from src.display.grid_display import GridDisplay


class GameEngine:

    def __init__(self, generator=None, validator=None,
                 hint_provider=None, parser=None, display=None):
        self._generator = generator or PuzzleGenerator()
        self._validator = validator or GridValidator()
        self._hint_provider = hint_provider or HintProvider()
        self._parser = parser or CommandParser()
        self._display = display or GridDisplay()
        self._grid = None

    def start(self):
        print("Welcome to Sudoku!\n")
        while True:
            self._grid = self._generator.generate()
            self._play()
            again = input("\nPress Enter to play again or type 'quit' to exit: ").strip().lower()
            if again in ("quit", "q", "exit"):
                print("Thanks for playing!")
                break

    def _play(self):
        print("\nHere is your puzzle:")
        print(self._display.render(self._grid))

        while True:
            print("\nEnter command (e.g., A3 4, C5 clear, hint, check, quit):")
            user_input = input("> ").strip()
            command = self._parser.parse(user_input)

            if command.type == CommandType.QUIT:
                print("Thanks for playing!")
                raise SystemExit

            elif command.type == CommandType.CHECK:
                result = self._validator.validate(self._grid)
                print(result.message)

            elif command.type == CommandType.HINT:
                self._handle_hint()

            elif command.type == CommandType.PLACE:
                self._handle_place(command)

            elif command.type == CommandType.CLEAR:
                self._handle_clear(command)

            elif command.type == CommandType.INVALID:
                print(f"Invalid command: {command.error_message}")
                continue

            if command.type in (CommandType.PLACE, CommandType.CLEAR, CommandType.HINT):
                print("\nCurrent grid:")
                print(self._display.render(self._grid))

            if self._grid.is_complete():
                result = self._validator.validate(self._grid)
                if result.is_valid:
                    print("\nYou have successfully completed the Sudoku puzzle!")
                    return

    def _handle_hint(self):
        hint = self._hint_provider.get_hint(self._grid)
        if hint.found:
            row_label = SudokuGrid.ROWS[hint.row]
            print(f"Hint: Cell {row_label}{hint.col + 1} = {hint.value}")
        else:
            print("No empty cells left!")

    def _handle_place(self, command):
        row_label = SudokuGrid.ROWS[command.row]
        pos = f"{row_label}{command.col + 1}"
        cell = self._grid.get_cell(command.row, command.col)
        if cell.is_pre_filled:
            print(f"Invalid move. {pos} is pre-filled.")
            return
        self._grid.place_number(command.row, command.col, command.value)
        print("Move accepted.")

    def _handle_clear(self, command):
        row_label = SudokuGrid.ROWS[command.row]
        pos = f"{row_label}{command.col + 1}"
        cell = self._grid.get_cell(command.row, command.col)
        if cell.is_pre_filled:
            print(f"Invalid move. {pos} is pre-filled.")
            return
        self._grid.clear_cell(command.row, command.col)
        print("Cell cleared.")