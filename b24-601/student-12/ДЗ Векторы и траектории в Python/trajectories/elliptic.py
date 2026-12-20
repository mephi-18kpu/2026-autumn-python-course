import math

from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory


class EllipticTrajectory(Trajectory):
    def __init__(self, a: float, b: float, center: Vector2D | None = None):
        if not (a > 0 and b > 0):
            raise ValueError("Полуоси должны быть положительными")
        self.a = a
        self.b = b
        if center is None:
            center = Vector2D(0, 0)
        self.center = center

    def __call__(self, t: float) -> Vector2D:
        offset = Vector2D(self.a * math.cos(t), self.b * math.sin(t))
        # Прибавляю координаты центра, чтобы сдвинуть эллипс из начала координат.
        return self.center + offset


class EllipticTrajectoryFactory(TrajectoryFactory):
    def from_console(self) -> EllipticTrajectory:
        print("Эллипс")
        x = float(input("Координата x центра: "))
        y = float(input("Координата y центра: "))
        a = float(input("Полуось a (> 0): "))
        b = float(input("Полуось b (> 0): "))
        return EllipticTrajectory(a, b, Vector2D(x, y))
