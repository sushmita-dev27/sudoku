from dataclasses import dataclass
from src.models.sudoku_grid import SudokuGrid


@dataclass
class HintResult:
    found: bool
    row: int = -1
    col: int = -1
    value: int = 0
    
    
class HintProvider:

    def get_hint(self, grid: SudokuGrid) -> HintResult:
        for r in range(SudokuGrid.SIZE):
            for c in range(SudokuGrid.SIZE):
                if grid.get_cell(r, c).is_empty():
                    value = grid.get_solution_value(r, c)
                    return HintResult(found=True, row=r, col=c, value=value)
        return HintResult(found=False)
                