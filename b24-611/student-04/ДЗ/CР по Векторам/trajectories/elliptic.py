
from math import sin, cos, isfinite
from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory


class EllipticTrajectory(Trajectory):

    def __init__(self, a: float, b: float,
                 center: Vector2D) -> None:

        self._a = a
        self._b = b
        self._center = center

    def __call__(self, t: float) -> Vector2D:

        return Vector2D(
            self._center.x + self._a * cos(t),
            self._center.y + self._b * sin(t)
        )


class EllipticTrajectoryFactory(TrajectoryFactory):

    def from_console(self) -> EllipticTrajectory:

        while True:
            try:
                center = Vector2D(
                    float(input("Координата центра X: ")),
                    float(input("Координата центра Y: "))
                )

                a = float(input("Полуось a: "))
                b = float(input("Полуось b: "))

                if not (isfinite(center.x) and isfinite(center.y)):
                    raise ValueError("Координаты должны быть конечными")

                if not (isfinite(a) and isfinite(b)):
                    raise ValueError("Полуоси должны быть конечными")

                if a <= 0 or b <= 0:
                    raise ValueError("Полуоси должны быть положительными")

            except ValueError as error:
                print(f"Ошибка: {error}")

            else:
                return EllipticTrajectory(a, b, center)
