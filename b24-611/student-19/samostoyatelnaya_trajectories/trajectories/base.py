from abc import ABC, abstractmethod

class Trajectory(ABC):

    @abstractmethod
    def __call__(self, *args, **kwargs):
        pass



class TrajectoryFactory(ABC):

    @classmethod
    @abstractmethod
    def from_console(cls) -> Trajectory:
        pass
