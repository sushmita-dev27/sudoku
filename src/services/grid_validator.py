from typing import List
from src.models.sudoku_grid import SudokuGrid


class ValidationResult:
    def __init__(self,is_valid:bool,message:str=""):
        self.is_valid=is_valid
        self.message=message
        
        
class GridValidator:
    
    def validate(self,grid:SudokuGrid)->ValidationResult:
        values=grid.get_values()
        
        for r in range(9):
            result=self._check_group(
                [values[r][c] for c in range(9)],
                f"Row {SudokuGrid.ROWS[r]}"
            )
            if not result.is_valid:
                return result
            
        for c in range(9):
            result = self._check_group(
                [values[r][c] for r in range(9)],
                f"Column {c + 1}"
            )
            if not result.is_valid:
                return result
            
        for box_r in range(3):
            for box_c in range(3):
                nums=[]
                for r in range(3):
                    for c in range(3):
                        nums.append(values[box_r *3 +r][box_c*3+c])
                result=self._check_group(nums,"the same 3x3 subgrid")
                if not result.is_valid:
                    return result
                
        return ValidationResult(True,"No rule violations detected.")
    
    def _check_group(self,values:List[int],group_name:str)->ValidationResult:
        seen=set()
        for v in values:
            if v ==0:
                continue
            if v in seen:
                return ValidationResult(False,f"Number {v} already exists in {group_name}.")
            seen.add(v)
        return ValidationResult(True)            