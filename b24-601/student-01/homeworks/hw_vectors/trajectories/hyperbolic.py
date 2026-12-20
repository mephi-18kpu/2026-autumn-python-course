from math import cosh, isfinite, sinh

from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory


class HyperbolicTrajectory(Trajectory):
    def __init__(self, a: float, b: float, sign: int = 1) -> None:
        if not (a > 0 and b > 0):
            raise ValueError("Параметры a и b должны быть положительными.")
        if sign not in (1, -1):
            raise ValueError("Знак ветви должен быть 1 или -1.")

        self._a: float = a
        self._b: float = b
        self._sign: int = sign

    def __call__(self, t: float) -> Vector2D:
        return Vector2D(self._sign * self._a * cosh(t), self._b * sinh(t))


class HyperbolicTrajectoryFactory(TrajectoryFactory):
    def from_console(self) -> HyperbolicTrajectory:
        while True:
            try:
                a = float(input("Параметр a = "))
                b = float(input("Параметр b = "))
                sign = int(input("Ветвь (1 - правая, -1 - левая) = "))
                if not (isfinite(a) and isfinite(b)):
                    raise ValueError("Параметры a и b должны быть конечными числами.")
                return HyperbolicTrajectory(a, b, sign)
            except ValueError as error:
                print(f"Введите параметры траектории заново. {error}")
