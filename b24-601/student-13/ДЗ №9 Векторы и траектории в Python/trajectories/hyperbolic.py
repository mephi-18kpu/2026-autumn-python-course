import math

from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory, check_axes


class HyperbolicTrajectory(Trajectory):
    def __init__(self, a, b, sign):
        check_axes(a, b)
        if sign not in (-1, 1):
            raise ValueError("Допустимые значения ветви — 1 и -1")
        self.a = a
        self.b = b
        self.sign = sign

    def __call__(self, t: float) -> Vector2D:
        return Vector2D(
            self.sign * self.a * math.cosh(t),
            self.b * math.sinh(t),
        )


class HyperbolicTrajectoryFactory(TrajectoryFactory):
    def from_console(self):
        print("Параметры гиперболы")
        a = float(input("a = "))
        b = float(input("b = "))
        branch = int(input("Выберите ветвь (-1 слева, 1 справа): "))
        return HyperbolicTrajectory(a, b, branch)
