class Shape:
    area: list[list[int]]
    
    def __init__(self, area: list[list[int]]):
        self.area = area
        
    def __str__(self) -> str:
        return f"Shape(area={self.area})"
    
    def __repr__(self) -> str:
        return f"Shape(area={self.area})"
    
    def __eq__(self, other: 'Shape') -> bool:
        return self.area == other.area