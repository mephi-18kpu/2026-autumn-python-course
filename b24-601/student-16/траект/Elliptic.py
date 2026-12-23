from math import cos, sin, isfinite, pi

from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory



class EllipticTrajectory(Trajectory):

    def __init__(self, center: Vector2D, a: float, b: float) -> None:
        if a <= 0 or b <= 0:
            raise ValueError("Полуоси должны быть положительными.")
        self._center: Vector2D = center
        self._a: float = a
        self._b: float = b

    def __call__(self, t: float) -> Vector2D:
        x = self._center.x + self._a * cos(t)
        y = self._center.y + self._b * sin(t)
        return Vector2D(x, y)


class EllipticTrajectoryFactory(TrajectoryFactory):

    def from_console(self) -> EllipticTrajectory:
        while True:
            try:
                center = Vector2D(
                    float(input("Центр эллипса, x = ")),
                    float(input("Центр эллипса, y = ")),
                )
                if not (isfinite(center.x) and isfinite(center.y)):
                    raise ValueError("Координаты центра должны быть конечными числами.")

                a = float(input("Полуось a (положительная) = "))
                b = float(input("Полуось b (положительная) = "))
                if not (isfinite(a) and isfinite(b)):
                    raise ValueError("Полуоси должны быть конечными числами.")
                if a <= 0 or b <= 0:
                    raise ValueError("Полуоси должны быть положительными.")
            except ValueError as error:
                print(f"Введите параметры эллипса заново. {error}")
            else:
                return EllipticTrajectory(center, a, b)


