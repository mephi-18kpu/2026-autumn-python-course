import math

from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory


class HyperbolicTrajectory(Trajectory):
    def __init__(self, a: float, b: float, sign: int):
        if not (a > 0 and b > 0):
            raise ValueError("Параметры a и b должны быть положительными")
        if sign not in (1, -1):
            raise ValueError("Знак ветви должен быть 1 или -1")
        self.a = a
        self.b = b
        self.sign = sign

    def __call__(self, t: float) -> Vector2D:
        # Для левой ветви меняется только знак x.
        x = self.sign * self.a * math.cosh(t)
        y = self.b * math.sinh(t)
        return Vector2D(x, y)


class HyperbolicTrajectoryFactory(TrajectoryFactory):
    def from_console(self) -> HyperbolicTrajectory:
        print("Гипербола")
        a = float(input("Параметр a (> 0): "))
        b = float(input("Параметр b (> 0): "))
        sign = int(input("Ветвь (1 — правая, -1 — левая): "))
        return HyperbolicTrajectory(a, b, sign)
