from multiprocessing import connection

class Node:
    value = None
    deep_lvl = None
    
    def __init__(self, values):
        if type(values) == str:   
            self.connections = set([values])
        else:
            self.connections = set(values)
        
    def updateNode(self, values):
        if type(values) == str:
            self.connections.add(values)
        else:
            self.connections.update(values)
       
    
    def getLenght(self) -> int:
        return len(self.connections)
