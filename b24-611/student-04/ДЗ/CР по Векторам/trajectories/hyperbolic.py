
from math import sinh, cosh, isfinite
from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory


class HyperbolicTrajectory(Trajectory):

    def __init__(self, a: float, b: float,
                 branch: int) -> None:

        self._a = a
        self._b = b
        self._branch = branch

    def __call__(self, t: float) -> Vector2D:

        return Vector2D(
            self._branch * self._a * cosh(t),
            self._b * sinh(t)
        )


class HyperbolicTrajectoryFactory(TrajectoryFactory):

    def from_console(self) -> HyperbolicTrajectory:

        while True:
            try:
                a = float(input("Параметр a: "))
                b = float(input("Параметр b: "))

                branch = int(input("Ветвь (1 или -1): "))

                if not (isfinite(a) and isfinite(b)):
                    raise ValueError("Параметры должны быть конечными")

                if a <= 0 or b <= 0:
                    raise ValueError("Параметры должны быть положительными")

                if branch not in (-1, 1):
                    raise ValueError("Ветвь должна быть 1 или -1")

            except ValueError as error:
                print(f"Ошибка: {error}")

            else:
                return HyperbolicTrajectory(a, b, branch)
