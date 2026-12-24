from abc import ABC, abstractmethod

from vector2d import Vector2D


class Trajectory(ABC):
    @abstractmethod
    def __call__(self, t: float) -> Vector2D:
        """Вычислить положение точки при заданном t."""


class TrajectoryFactory(ABC):
    @abstractmethod
    def from_console(self) -> Trajectory:
        """Прочитать параметры и создать траекторию."""
