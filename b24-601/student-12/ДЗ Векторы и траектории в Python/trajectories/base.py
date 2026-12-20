from abc import ABC, abstractmethod

from vector2d import Vector2D


# У каждой кривой своя формула, но вызываются они одинаково — trajectory(t).
class Trajectory(ABC):
    @abstractmethod
    def __call__(self, t: float) -> Vector2D:
        pass


class TrajectoryFactory(ABC):
    @abstractmethod
    def from_console(self) -> Trajectory:
        pass
