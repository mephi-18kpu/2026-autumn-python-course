from math import cosh,sinh,isfinite
from vector2d import Vector2D
from .base import Trajectory,TrajectoryFactory

class HyperbolicTrajectory(Trajectory):
    def __init__(self,a,b,sign):
        if not all(map(isfinite,(a,b))) or not (a>0 and b>0) or sign not in (-1,1): raise ValueError('Нужны положительные a, b и знак 1 или -1')
        self._a,self._b,self._sign=a,b,sign
    def __call__(self, t):
        return Vector2D(self._a * cosh(t) * self._sign, self._b * sinh(t))

class HyperbolicTrajectoryFactory(TrajectoryFactory):
    def from_console(self):
        while True:
            try: return HyperbolicTrajectory(float(input('a = ')),float(input('b = ')),int(input('Знак ветви = ')))
            except ValueError as error: print(error)
