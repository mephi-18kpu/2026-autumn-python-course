from math import cos,sin,isfinite
from vector2d import Vector2D
from .base import Trajectory,TrajectoryFactory

class EllipticTrajectory(Trajectory):
    def __init__(self,center,a,b):
        if not all(map(isfinite,(center.x,center.y,a,b))) or not (a>0 and b>0): raise ValueError('Нужны конечные координаты и положительные полуоси')
        self._center,self._a,self._b=center,a,b
    def __call__(self, t):
        x = self._center.x + self._a * cos(t)
        y = self._center.y + self._b * sin(t)
        return Vector2D(x, y)

class EllipticTrajectoryFactory(TrajectoryFactory):
    def from_console(self):
        while True:
            try:
                center=Vector2D(float(input('Центр, x = ')),float(input('Центр, y = ')))
                return EllipticTrajectory(center,float(input('a = ')),float(input('b = ')))
            except ValueError as error: print(error)
