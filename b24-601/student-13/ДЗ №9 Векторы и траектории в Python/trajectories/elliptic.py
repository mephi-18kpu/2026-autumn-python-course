from math import cos, sin

from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory, check_axes


class EllipticTrajectory(Trajectory):
    def __init__(self, a, b, center=None):
        check_axes(a, b)
        self.a = a
        self.b = b
        self.center = Vector2D(0, 0) if center is None else center

    def __call__(self, t: float) -> Vector2D:
        x = self.center.x + self.a * cos(t)
        y = self.center.y + self.b * sin(t)
        return Vector2D(x, y)


class EllipticTrajectoryFactory(TrajectoryFactory):
    def from_console(self):
        center = self.read_vector("Центр эллипса")
        a = float(input("Горизонтальная полуось: "))
        b = float(input("Вертикальная полуось: "))
        return EllipticTrajectory(a, b, center=center)
