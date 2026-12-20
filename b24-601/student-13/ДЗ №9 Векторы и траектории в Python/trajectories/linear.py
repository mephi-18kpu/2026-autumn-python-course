from dataclasses import dataclass

from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory


@dataclass
class LinearTrajectory(Trajectory):
    start: Vector2D
    direction: Vector2D

    def __call__(self, t: float) -> Vector2D:
        shift = self.direction * t
        return self.start + shift


class LinearTrajectoryFactory(TrajectoryFactory):
    def from_console(self):
        origin = self.read_vector("Начальная точка прямой")
        direction = self.read_vector("Вектор направления")
        return LinearTrajectory(origin, direction)
