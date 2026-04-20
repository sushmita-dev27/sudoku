from src.models.sudoku_grid import SudokuGrid
from src.services.hint_provider import HintProvider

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


def make_grid():
    return SudokuGrid(INITIAL, SOLUTION)


class TestHintProvider:

    def setup_method(self):
        self.provider = HintProvider()

    def test_hint_found_on_partial_grid(self):
        grid = make_grid()
        result = self.provider.get_hint(grid)
        assert result.found is True

    def test_hint_returns_correct_value_from_solution(self):
        grid = make_grid()
        result = self.provider.get_hint(grid)
        assert result.value == SOLUTION[result.row][result.col]

    def test_hint_points_to_empty_cell(self):
        grid = make_grid()
        result = self.provider.get_hint(grid)
        assert grid.get_cell(result.row, result.col).is_empty() is True

    def test_hint_first_empty_cell_is_a3(self):
        grid = make_grid()
        result = self.provider.get_hint(grid)
        assert result.row == 0
        assert result.col == 2
        assert result.value == 4        # solution A3 = 4

    def test_hint_not_found_on_full_grid(self):
        grid = SudokuGrid(SOLUTION, SOLUTION)
        result = self.provider.get_hint(grid)
        assert result.found is False

    def test_hint_skips_already_filled_cells(self):
        grid = make_grid()
        grid.place_number(0, 2, 4)     # fill A3
        grid.place_number(0, 3, 6)     # fill A4
        result = self.provider.get_hint(grid)
        assert result.row == 0
        assert result.col == 5         # next empty is A6
        assert result.value == 8       # solution A6 = 8