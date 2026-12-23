from math import cos, sin, isfinite
from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory


class EllipticTrajectory(Trajectory):
    def __init__(self, a, b, center=None):
        if not (isfinite(a) and isfinite(b) and a > 0 and b > 0):
            raise ValueError("Полуоси должны быть положительными")

        self._a = a
        self._b = b
        self._center = center if center is not None else Vector2D(0, 0)

        if not (isfinite(self._center.x) and isfinite(self._center.y)):
            raise ValueError("Координаты центра должны быть конечными")

    def __call__(self, t):
        return self._center + Vector2D(
            self._a * cos(t),
            self._b * sin(t)
        )


class EllipticTrajectoryFactory(TrajectoryFactory):
    def from_console(self):
        while True:
            try:
                x = float(input("Центр эллипса, x = "))
                y = float(input("Центр эллипса, y = "))
                a = float(input("Полуось a = "))
                b = float(input("Полуось b = "))

                return EllipticTrajectory(
                    a, b, center=Vector2D(x, y)
                )

            except ValueError as error:
                print(f"Повторите ввод. {error}")
