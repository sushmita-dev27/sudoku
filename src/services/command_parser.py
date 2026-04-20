from dataclasses import dataclass, field
from enum import Enum
from src.models.sudoku_grid import SudokuGrid


class CommandType(Enum):
    PLACE = "place"
    CLEAR = "clear"
    HINT = "hint"
    CHECK = "check"
    QUIT = "quit"
    INVALID = "invalid"


@dataclass
class Command:
    type: CommandType
    row: int = -1
    col: int = -1
    value: int = 0
    error_message: str = ""


class CommandParser:

    def parse(self, input_str: str) -> Command:
        parts = input_str.strip().split()

        if not parts:
            return Command(CommandType.INVALID, error_message="Empty command.")

        keyword = parts[0].lower()

        if keyword == "hint":
            return Command(CommandType.HINT)

        if keyword == "check":
            return Command(CommandType.CHECK)

        if keyword in ("quit", "exit", "q"):
            return Command(CommandType.QUIT)

        if len(parts) < 2:
            return Command(CommandType.INVALID, error_message="Invalid command format.")

        try:
            row, col = SudokuGrid.parse_position(parts[0])
        except ValueError as e:
            return Command(CommandType.INVALID, error_message=str(e))

        if parts[1].lower() == "clear":
            return Command(CommandType.CLEAR, row=row, col=col)

        try:
            value = int(parts[1])
            if value < 1 or value > 9:
                return Command(CommandType.INVALID, error_message="Number must be between 1 and 9.")
            return Command(CommandType.PLACE, row=row, col=col, value=value)
        except ValueError:
            return Command(CommandType.INVALID, error_message=f"Invalid value: {parts[1]}")