from math import isfinite
from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory

class LinearTrajectory(Trajectory):
    def __init__(self,start,direction):
        self._start,self._direction=start,direction
    def __call__(self,t): return self._start+t*self._direction

class LinearTrajectoryFactory(TrajectoryFactory):
    def from_console(self):
        while True:
            try:
                start=Vector2D(float(input('Начальная точка, x = ')),float(input('Начальная точка, y = ')))
                direction=Vector2D(float(input('Направление, x = ')),float(input('Направление, y = ')))
                if not all(map(isfinite,(start.x,start.y,direction.x,direction.y))): raise ValueError('Нужны конечные числа')
                return LinearTrajectory(start,direction)
            except ValueError as error: print(error)
