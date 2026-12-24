import math

from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory


class EllipticTrajectory(Trajectory):
    def __init__(self, a: float, b: float, center: Vector2D | None = None) -> None:
        if not (a > 0 and b > 0):
            raise ValueError("Полуоси должны быть положительными")
        self.a = a
        self.b = b
        self.center = center if center is not None else Vector2D(0, 0)

    def __call__(self, t: float) -> Vector2D:
        return self.center + Vector2D(self.a * math.cos(t), self.b * math.sin(t))


class EllipticTrajectoryFactory(TrajectoryFactory):
    def from_console(self) -> EllipticTrajectory:
        x, y = map(float, input("Эллипс. Центр x y: ").split())
        a, b = map(float, input("Полуоси a b: ").split())
        return EllipticTrajectory(a, b, Vector2D(x, y))
