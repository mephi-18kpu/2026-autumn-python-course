from math import cosh, sinh, isfinite

from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory



class HyperbolicTrajectory(Trajectory):

    def __init__(self, a: float, b: float, sign: int) -> None:
        if a <= 0 or b <= 0:
            raise ValueError("Параметры a и b должны быть положительными.")
        if sign not in (1, -1):
            raise ValueError("Знак ветви должен быть 1 или -1.")
        self._a: float = a
        self._b: float = b
        self._sign: int = sign

    def __call__(self, t: float) -> Vector2D:
        x = self._sign * self._a * cosh(t)
        y = self._b * sinh(t)
        return Vector2D(x, y)


class HyperbolicTrajectoryFactory(TrajectoryFactory):

    def from_console(self) -> HyperbolicTrajectory:
        while True:
            try:
                a = float(input("Параметр a (положительный) = "))
                b = float(input("Параметр b (положительный) = "))
                if not (isfinite(a) and isfinite(b)):
                    raise ValueError("Параметры должны быть конечными числами.")
                if a <= 0 or b <= 0:
                    raise ValueError("Параметры a и b должны быть положительными.")

                sign = int(input("Знак ветви (1 — правая, -1 — левая) = "))
                if sign not in (1, -1):
                    raise ValueError("Знак ветви должен быть 1 или -1.")
            except ValueError as error:
                print(f"Введите параметры гиперболы заново. {error}")
            else:
                return HyperbolicTrajectory(a, b, sign)
