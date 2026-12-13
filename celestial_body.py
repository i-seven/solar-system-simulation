from typing import Tuple

class Body:
    name:str
    pos:Tuple[float,float]
    velocity:Tuple[float,float]
    radius:int
    mass:float
    color:Tuple[int,int,int]

    def __init__(
        self,
        name: str,
        pos:tuple,
        velocity:tuple,
        raduis:int,
        mass:float,
        color:tuple
        ):
            self.name = name
            self.pos = pos
            self.velocity = velocity
            self.radius= raduis
            self.mass = mass
            self.color = color
        

