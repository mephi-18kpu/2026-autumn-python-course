import math

from .base import Trajectory, TrajectoryFactory
from trajectories.vector2d import Vector2D


class EllipticTrajectory(Trajectory):
    def __init__(self, center: Vector2D, a: float, b: float):
        if not (a > 0 and b > 0):
            raise ValueError("Полуоси должны быть положительными")
        self._center = center
        self._a = a
        self._b = b

    def __call__(self, t: float | int) -> Vector2D:
        x = self._center.x + self._a * math.cos(t)
        y = self._center.y + self._b * math.sin(t)
        return Vector2D(x, y)


class EllipticTrajectoryFactory(TrajectoryFactory):
    @classmethod
    def from_console(cls) -> Trajectory:
        center_x = float(input("Введите координату X центра: "))
        center_y = float(input("Введите координату Y центра: "))
        a = float(input("Введите полуось a: "))
        b = float(input("Введите полуось b: "))
        return EllipticTrajectory(Vector2D(center_x, center_y), a, b)
