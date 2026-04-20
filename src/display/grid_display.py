from src.models.sudoku_grid import SudokuGrid


class GridDisplay:

    def render(self, grid: SudokuGrid) -> str:
        lines = []
        lines.append("    1 2 3 4 5 6 7 8 9")
        for r in range(SudokuGrid.SIZE):
            row_label = SudokuGrid.ROWS[r]
            cells = []
            for c in range(SudokuGrid.SIZE):
                cell = grid.get_cell(r, c)
                cells.append(str(cell.value) if not cell.is_empty() else "_")
            lines.append(f"  {row_label} {' '.join(cells)}")
        return "\n".join(lines)