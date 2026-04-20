from src.services.puzzle_generator import PuzzleGenerator
from src.services.grid_validator import GridValidator


class TestPuzzleGenerator:

    def setup_method(self):
        self.generator = PuzzleGenerator()
        self.validator = GridValidator()

    def test_generated_grid_has_30_pre_filled_cells(self):
        grid = self.generator.generate()
        values = grid.get_values()
        filled_count = sum(
            1 for r in range(9)
            for c in range(9)
            if values[r][c] != 0
        )
        assert filled_count == 30

    def test_solution_has_no_empty_cells(self):
        grid = self.generator.generate()
        for r in range(9):
            for c in range(9):
                assert grid.get_solution_value(r, c) != 0

    def test_solution_is_valid_sudoku(self):
        from src.models.sudoku_grid import SudokuGrid
        grid = self.generator.generate()
        solution_values = [
            [grid.get_solution_value(r, c) for c in range(9)]
            for r in range(9)
        ]
        full_grid = SudokuGrid(solution_values, solution_values)
        result = self.validator.validate(full_grid)
        assert result.is_valid is True

    def test_pre_filled_cells_match_solution(self):
        grid = self.generator.generate()
        for r in range(9):
            for c in range(9):
                cell = grid.get_cell(r, c)
                if cell.is_pre_filled:
                    assert cell.value == grid.get_solution_value(r, c)

    def test_empty_cells_are_not_pre_filled(self):
        grid = self.generator.generate()
        for r in range(9):
            for c in range(9):
                cell = grid.get_cell(r, c)
                if cell.is_empty():
                    assert cell.is_pre_filled is False

    def test_two_generated_puzzles_are_different(self):
        grid1 = self.generator.generate()
        grid2 = self.generator.generate()
        assert grid1.get_values() != grid2.get_values()