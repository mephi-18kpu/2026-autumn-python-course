from abc import ABC, abstractmethod

from vector2d import Vector2D


class Trajectory(ABC):
    @abstractmethod
    def __call__(self, t: float) -> Vector2D:
        raise NotImplementedError


class TrajectoryFactory(ABC):
    @abstractmethod
    def from_console(self) -> Trajectory:
        raise NotImplementedError

    @staticmethod
    def read_vector(title):
        print(title)
        x = float(input("x = "))
        y = float(input("y = "))
        return Vector2D(x, y)


def check_axes(a, b):
    if not (a > 0 and b > 0):
        raise ValueError("Нужны положительные a и b")
