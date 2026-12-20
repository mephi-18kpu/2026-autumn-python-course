from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory


class LinearTrajectory(Trajectory):
    def __init__(self, start: Vector2D, direction: Vector2D):
        self.start = start
        self.direction = direction

    def __call__(self, t: float) -> Vector2D:
        # При t = 0 получаю начальную точку.
        return self.start + t * self.direction


class LinearTrajectoryFactory(TrajectoryFactory):
    def from_console(self) -> LinearTrajectory:
        print("Прямая")
        x = float(input("Начальная координата x: "))
        y = float(input("Начальная координата y: "))
        dx = float(input("Направление по x: "))
        dy = float(input("Направление по y: "))
        return LinearTrajectory(Vector2D(x, y), Vector2D(dx, dy))
