import random
from typing import List
from src.models.sudoku_grid import SudokuGrid


class PuzzleGenerator:
    PRE_FILLED_COUNT = 30

    def generate(self) -> SudokuGrid:
        solution = self._generate_solution()
        initial = self._remove_cells(solution)
        return SudokuGrid(initial, solution)
    
    
    def _generate_solution(self) -> List[List[int]]:
        grid = [[0] * 9 for _ in range(9)]
        self._solve(grid)
        return grid
    
    def _solve(self, grid: List[List[int]]) -> bool:
        for r in range(9):
            for c in range(9):
                if grid[r][c] == 0:
                    numbers = list(range(1, 10))
                    random.shuffle(numbers)
                    for num in numbers:
                        if self._is_valid(grid, r, c, num):
                            grid[r][c] = num
                            if self._solve(grid):
                                return True
                            grid[r][c] = 0
                    return False
        return True

    def _is_valid(self, grid: List[List[int]], row: int, col: int, num: int) -> bool:
        if num in grid[row]:
            return False
        if num in [grid[r][col] for r in range(9)]:
            return False
        br, bc = (row // 3) * 3, (col // 3) * 3
        for r in range(br, br + 3):
            for c in range(bc, bc + 3):
                if grid[r][c] == num:
                    return False
        return True

    def _remove_cells(self, solution: List[List[int]]) -> List[List[int]]:
        initial = [row[:] for row in solution]
        cells = [(r, c) for r in range(9) for c in range(9)]
        random.shuffle(cells)
        to_remove = 81 - self.PRE_FILLED_COUNT
        for r, c in cells[:to_remove]:
            initial[r][c] = 0
        return initial