from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory


class LinearTrajectory(Trajectory):
    def __init__(self, start: Vector2D, direction: Vector2D) -> None:
        self.start = start
        self.direction = direction

    def __call__(self, t: float) -> Vector2D:
        return self.start + t * self.direction


class LinearTrajectoryFactory(TrajectoryFactory):
    def from_console(self) -> LinearTrajectory:
        x, y = map(float, input("Прямая. Начальная точка x y: ").split())
        vx, vy = map(float, input("Направление vx vy: ").split())
        return LinearTrajectory(Vector2D(x, y), Vector2D(vx, vy))
