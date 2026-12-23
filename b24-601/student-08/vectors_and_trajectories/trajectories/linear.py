from math import isfinite
from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory


class LinearTrajectory(Trajectory):
    def __init__(self, start, direction):
        self._start = start
        self._direction = direction

    def __call__(self, t):
        return self._start + t * self._direction


class LinearTrajectoryFactory(TrajectoryFactory):
    def from_console(self):
        while True:
            try:
                x = float(input("Начальная точка, x = "))
                y = float(input("Начальная точка, y = "))
                dx = float(input("Направление, x = "))
                dy = float(input("Направление, y = "))

                if not all(isfinite(v) for v in (x, y, dx, dy)):
                    raise ValueError("Числа должны быть конечными")

                return LinearTrajectory(
                    Vector2D(x, y), Vector2D(dx, dy)
                )

            except ValueError as error:
                print(f"Повторите ввод. {error}")
