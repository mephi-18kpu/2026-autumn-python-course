# System imports
from math import cos, isfinite, sin

# External imports

# User imports
from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory

#############################################


class EllipticTrajectory(Trajectory):


    def __init__(
        self,
        a: float,
        b: float,
        center: Vector2D | None = None,
    ) -> None:

        if not (isfinite(a) and a > 0 and isfinite(b) and b > 0):
            raise ValueError("Полуоси a и b должны быть положительными конечными числами.")

        self._a: float = a
        self._b: float = b
        self._center: Vector2D = center if center is not None else Vector2D(0.0, 0.0)

    def __call__(self, t: float) -> Vector2D:
        offset = Vector2D(self._a * cos(t), self._b * sin(t))
        return self._center + offset


class EllipticTrajectoryFactory(TrajectoryFactory):


    def from_console(self) -> EllipticTrajectory:
        while True:
            try:
                cx = float(input("Центр эллипса, x0 = "))
                cy = float(input("Центр эллипса, y0 = "))
                if not (isfinite(cx) and isfinite(cy)):
                    raise ValueError("Координаты центра должны быть конечными числами.")

                a = float(input("Полуось a = "))
                b = float(input("Полуось b = "))
                return EllipticTrajectory(a, b, center=Vector2D(cx, cy))
            except ValueError as error:
                print(f"Введите параметры эллипса заново. {error}")
