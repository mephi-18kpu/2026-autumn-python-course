from abc import ABC, abstractmethod

class Trajectory(ABC):

    @abstractmethod
    def __call__(self, t: float) -> Vector2D:
        ...

class TrajectoryFactory(ABC):

    @abstractmethod
    def from_console(self) -> Trajectory:
        ...

