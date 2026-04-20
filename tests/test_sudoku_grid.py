import pytest 
from src.models.sudoku_grid import SudokuGrid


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


def make_grid():
    return SudokuGrid(INITIAL, SOLUTION)


class TestSudokuGrid:

    # --- Grid creation ---

    def test_pre_filled_cell_has_correct_value(self):
        grid = make_grid()
        assert grid.get_cell(0, 0).value == 5        # A1 = 5

    def test_pre_filled_cell_is_marked(self):
        grid = make_grid()
        assert grid.get_cell(0, 0).is_pre_filled is True   # A1 is pre-filled

    def test_empty_cell_has_zero_value(self):
        grid = make_grid()
        assert grid.get_cell(0, 2).is_empty() is True      # A3 is empty

    def test_empty_cell_is_not_pre_filled(self):
        grid = make_grid()
        assert grid.get_cell(0, 2).is_pre_filled is False  # A3 is not pre-filled

    # --- place_number ---

    def test_place_number_in_empty_cell(self):
        grid = make_grid()
        grid.place_number(0, 2, 4)                         # place 4 at A3
        assert grid.get_cell(0, 2).value == 4

    def test_place_number_in_pre_filled_raises(self):
        grid = make_grid()
        with pytest.raises(ValueError):
            grid.place_number(0, 0, 9)                     # A1 is pre-filled

    # --- clear_cell ---

    def test_clear_user_placed_cell(self):
        grid = make_grid()
        grid.place_number(0, 2, 4)
        grid.clear_cell(0, 2)
        assert grid.get_cell(0, 2).is_empty() is True

    def test_clear_pre_filled_cell_raises(self):
        grid = make_grid()
        with pytest.raises(ValueError):
            grid.clear_cell(0, 0)                          # A1 is pre-filled

    # --- get_solution_value ---

    def test_solution_value_is_correct(self):
        grid = make_grid()
        assert grid.get_solution_value(0, 2) == 4         # A3 solution = 4

    # --- is_complete ---

    def test_grid_is_not_complete_at_start(self):
        grid = make_grid()
        assert grid.is_complete() is False

    def test_grid_is_complete_when_fully_filled(self):
        grid = SudokuGrid(SOLUTION, SOLUTION)              # all cells filled
        assert grid.is_complete() is True

    # --- parse_position ---

    def test_parse_position_a1(self):
        assert SudokuGrid.parse_position("A1") == (0, 0)

    def test_parse_position_e5(self):
        assert SudokuGrid.parse_position("E5") == (4, 4)

    def test_parse_position_i9(self):
        assert SudokuGrid.parse_position("I9") == (8, 8)

    def test_parse_position_lowercase(self):
        assert SudokuGrid.parse_position("a3") == (0, 2)  # lowercase works

    def test_parse_position_invalid_row(self):
        with pytest.raises(ValueError):
            SudokuGrid.parse_position("Z3")               # Z is not a valid row

    def test_parse_position_invalid_length(self):
        with pytest.raises(ValueError):
            SudokuGrid.parse_position("A10")              # too long

    def test_parse_position_invalid_column(self):
        with pytest.raises(ValueError):
            SudokuGrid.parse_position("AX")               # X is not a number
