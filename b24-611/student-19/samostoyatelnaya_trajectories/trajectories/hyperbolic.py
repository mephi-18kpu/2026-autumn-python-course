import math

from .base import Trajectory, TrajectoryFactory
from trajectories.vector2d import Vector2D


class HyperbolicTrajectory(Trajectory):
    def __init__(self, a: float, b: float, branch: int = 1):
        if not (a > 0 and b > 0):
            raise ValueError("a и b должны быть положительными")
        if branch not in (-1, 1):
            raise ValueError("Знак ветви должен быть 1 или -1")
        self._a = a
        self._b = b
        self._branch = branch

    def __call__(self, t: float | int) -> Vector2D:
        x = self._branch * self._a * math.cosh(t)
        y = self._b * math.sinh(t)
        return Vector2D(x, y)


class HyperbolicTrajectoryFactory(TrajectoryFactory):
    @classmethod
    def from_console(cls) -> Trajectory:
        a = float(input("Введите параметр a: "))
        b = float(input("Введите параметр b: "))
        branch = int(input("Введите знак ветви (1 или -1): "))
        return HyperbolicTrajectory(a, b, branch)
