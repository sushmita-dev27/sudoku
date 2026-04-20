from typing import List
from src.models.cell import Cell

class SudokuGrid:
    ROWS="ABCDEFGHI"
    SIZE=9
    
    
    def __init__(self,initial_values:List[List[int]],solution:List[List[int]]):
        self._solution=[row[:] for row in solution]
        self._cells=[]
        for r in range(self.SIZE):
            row=[]
            for c in range(self.SIZE):
                val=initial_values[r][c]
                row.append(Cell(val,is_pre_filled=(val !=0)))
            self._cells.append(row)
            
    def get_cell(self,row:int,col:int)->Cell:
        return self._cells[row][col]
    
    def place_number(self,row:int,col:int,value:int)->None:
        self._cells[row][col].set_value(value)
        
    def clear_cell(self,row:int,col:int)->None:
        self._cells[row][col].clear()
        
    def get_solution_value(self,row:int,col:int)->int:
        return self._solution[row][col]
    
    def is_complete(self)->bool:
        for r in range(self.SIZE):
            for c in range(self.SIZE):
                if self._cells[r][c].is_empty():
                    return False
        return True
    
    def get_values(self)->List[List[int]]:
        return [
            [self._cells[r][c].value for c in range(self.SIZE)]
            for r in range(self.SIZE)
        ]
        
    @staticmethod
    def parse_position(pos:str):
        if len(pos)!=2:
            raise ValueError(f"Invalid position:{pos}")
        row_char=pos[0].upper()
        if row_char not in SudokuGrid.ROWS:
            raise ValueError(f"Invalid row:{row_char}")
        try:
            col=int(pos[1])-1
        except ValueError:
            raise ValueError(f"Invalid column")
        if col < 0 or col >= SudokuGrid.SIZE:
            raise ValueError(f"Column out of range: {pos[1]}")
        row = SudokuGrid.ROWS.index(row_char)
        return row,col
        
            