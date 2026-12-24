import math

from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory


class HyperbolicTrajectory(Trajectory):
    def __init__(self, a: float, b: float, sign: int) -> None:
        if not (a > 0 and b > 0):
            raise ValueError("Параметры гиперболы должны быть положительными")
        if sign not in (-1, 1):
            raise ValueError("Знак ветви должен быть 1 или -1")
        self.a = a
        self.b = b
        self.sign = sign

    def __call__(self, t: float) -> Vector2D:
        x = self.sign * self.a * math.cosh(t)
        y = self.b * math.sinh(t)
        return Vector2D(x, y)


class HyperbolicTrajectoryFactory(TrajectoryFactory):
    def from_console(self) -> HyperbolicTrajectory:
        a, b = map(float, input("Гипербола. Параметры a b: ").split())
        sign = int(input("Знак ветви (1 или -1): "))
        return HyperbolicTrajectory(a, b, sign)
