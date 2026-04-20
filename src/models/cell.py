class Cell:
    def __init__(self,value:int=0,is_pre_filled:bool=False):
        self._value=value
        self._is_pre_filled=is_pre_filled
        
    @property
    def value(self)->int:
        return self._value
    
    @property
    def is_pre_filled(self)->bool:
        return self._is_pre_filled
    
    def set_value(self,value:int)->None:
        if self._is_pre_filled:
            raise ValueError("Cannot modify a pre-filled cell")
        self._value=value


    def clear(self)->None:
        if self._is_pre_filled:
            raise ValueError("Cannot clear a pre-filled cell")
        self._value=0
        
        
    def is_empty(self)->bool:
        return self._value==0