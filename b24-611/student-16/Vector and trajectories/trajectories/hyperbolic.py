
from math import cosh, isfinite, sinh
from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory


class HyperbolicTrajectory(Trajectory):

    def __init__(self, a: float, b: float, branch: int = 1) -> None:

        if a <= 0 or b <= 0:
            raise ValueError("Параметры a и b должны быть строго положительными.")
        if branch not in (-1, 1):
            raise ValueError("Знак ветви должен быть равен 1 или -1.")
        self._a: float = a
        self._b: float = b
        self._branch: int = branch

    def __call__(self, t: float) -> Vector2D:

        x = self._branch * self._a * cosh(t)
        y = self._b * sinh(t)
        return Vector2D(x, y)


class HyperbolicTrajectoryFactory(TrajectoryFactory):

    def from_console(self) -> HyperbolicTrajectory:

        while True:
            try:
                a = float(input("Параметр гиперболы a (> 0) = "))
                b = float(input("Параметр гиперболы b (> 0) = "))
                if not (isfinite(a) and isfinite(b)):
                    raise ValueError("Параметры a и b должны быть конечными числами.")
                if a <= 0 or b <= 0:
                    raise ValueError("Параметры a и b должны быть строго положительными.")

                branch = int(input("Знак ветви (1 или -1) = "))
                if branch not in (-1, 1):
                    raise ValueError("Знак ветви должен быть равен 1 или -1.")
            except ValueError as error:
                print(f"Введите параметры гиперболы заново. {error}")
            else:
                return HyperbolicTrajectory(a, b, branch)
