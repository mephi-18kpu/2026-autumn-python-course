import math

from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory


class HyperbolicTrajectory(Trajectory):
    def __init__(self, a: float, b: float, sign: int) -> None:
        if not (math.isfinite(a) and math.isfinite(b) and a > 0 and b > 0):
            raise ValueError("Нужны положительные конечные параметры a и b")
        if sign not in (-1, 1):
            raise ValueError("Знак ветви должен быть 1 или -1")
        self._a = a
        self._b = b
        self._sign = sign

    def __call__(self, t: float) -> Vector2D:
        return Vector2D(self._sign * self._a * math.cosh(t), self._b * math.sinh(t))


class HyperbolicTrajectoryFactory(TrajectoryFactory):
    def from_console(self) -> HyperbolicTrajectory:
        while True:
            try:
                a = float(input("Гипербола, a = "))
                b = float(input("Гипербола, b = "))
                sign = int(input("Знак ветви (1 или -1): "))
                return HyperbolicTrajectory(a, b, sign)
            except ValueError as error:
                print(f"Введите параметры гиперболы заново. {error}")
