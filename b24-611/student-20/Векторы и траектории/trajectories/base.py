from abc import ABC, abstractmethod


class Trajectory(ABC):
    @abstractmethod
    def point(self, t: float) -> tuple[float, float]:
        """Возвращает точку (x, y) при значении параметра t."""


class TrajectoryFactory(ABC):
    @abstractmethod
    def from_console(self) -> Trajectory:
        """Читает параметры с клавиатуры и создаёт траекторию."""


def read_positive(prompt: str) -> float:
    value = float(input(prompt))
    if not value > 0:
        raise ValueError("Значение должно быть положительным")
    return value
