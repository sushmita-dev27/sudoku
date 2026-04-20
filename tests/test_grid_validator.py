from src.models.sudoku_grid import SudokuGrid
from src.services.grid_validator import GridValidator

SOLUTION = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],
    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],
    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 7, 9],
]

INITIAL = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]


def make_grid(initial=None):
    if initial is None:
        initial = INITIAL
    return SudokuGrid(initial, SOLUTION)


class TestGridValidator:

    def setup_method(self):
        self.validator = GridValidator()

    # --- Valid grid ---

    def test_valid_grid_no_violations(self):
        grid = SudokuGrid(SOLUTION, SOLUTION)
        result = self.validator.validate(grid)
        assert result.is_valid is True
        assert result.message == "No rule violations detected."

    def test_empty_cells_not_treated_as_violations(self):
        grid = make_grid()
        result = self.validator.validate(grid)
        assert result.is_valid is True

    # --- Row violations ---

    def test_duplicate_in_row(self):
        grid = make_grid()
        grid.place_number(0, 2, 3)       # A3 = 3, but A2 already has 3
        result = self.validator.validate(grid)
        assert result.is_valid is False
        assert "Row A" in result.message
        assert "3" in result.message

    # --- Column violations ---

    def test_duplicate_in_column(self):
        grid = make_grid()
        grid.place_number(2, 0, 5)       # C1 = 5, but A1 already has 5
        result = self.validator.validate(grid)
        assert result.is_valid is False
        assert "Column 1" in result.message
        assert "5" in result.message

    # --- Subgrid violations ---

    def test_duplicate_in_subgrid(self):
        grid = make_grid()
        grid.place_number(0, 6, 6)       # A7 = 6, but C8 already has 6 in same subgrid
        result = self.validator.validate(grid)
        assert result.is_valid is False
        assert "3x3 subgrid" in result.message
        assert "6" in result.message

    # --- Messages match assignment examples ---

    def test_row_violation_message_format(self):
        grid = make_grid()
        grid.place_number(0, 2, 3)
        result = self.validator.validate(grid)
        assert result.message == "Number 3 already exists in Row A."

    def test_column_violation_message_format(self):
        grid = make_grid()
        grid.place_number(2, 0, 5)
        result = self.validator.validate(grid)
        assert result.message == "Number 5 already exists in Column 1."

    def test_subgrid_violation_message_format(self):
        grid = make_grid()
        grid.place_number(0, 6, 6)       # A7 = 6, but C8 already has 6 in same subgrid
        result = self.validator.validate(grid)
        assert result.message == "Number 6 already exists in the same 3x3 subgrid."