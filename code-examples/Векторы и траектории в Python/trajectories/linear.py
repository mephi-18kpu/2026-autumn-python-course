"""Прямолинейная траектория и её консольная фабрика."""

# System imports
<<<<<<< HEAD

# External imports
import numpy as np
=======
from math import isfinite

# External imports
>>>>>>> origin/master

# User imports
from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory

#############################################


class LinearTrajectory(Trajectory):
    """Прямая, заданная точкой и направлением."""

<<<<<<< HEAD
    def __init__(
        self,
        start: Vector2D,
        direction: Vector2D,
        *,
        t_values: np.ndarray | None = None,
    ) -> None:
=======
    def __init__(self, start: Vector2D, direction: Vector2D) -> None:
>>>>>>> origin/master
        """Задать параметры прямой.

        Args:
            start: Положение при t = 0.
            direction: Изменение положения при увеличении t на единицу.
<<<<<<< HEAD
            t_values: Шкала обхода траектории.

        Raises:
            ValueError: Шкала не одномерна.
        """
        super().__init__(t_values=t_values)
=======
        """
>>>>>>> origin/master
        self._start: Vector2D = start
        self._direction: Vector2D = direction

    def __call__(self, t: float) -> Vector2D:
        """Вернуть положение на прямой для параметра t."""
        return self._start + t * self._direction


class LinearTrajectoryFactory(TrajectoryFactory):
    """Создать прямую по начальной точке и направлению."""

<<<<<<< HEAD
    def _create_trajectory(self) -> LinearTrajectory:
        """Прочитать начальную точку и направление."""
        start = self._read_vector("Начальная точка")
        direction = self._read_vector("Направление")
        return LinearTrajectory(start, direction)
=======
    def from_console(self) -> LinearTrajectory:
        """Прочитать начальную точку и направление.

        Returns:
            Прямолинейная траектория.
        """
        while True:
            try:
                start = Vector2D(
                    float(input("Начальная точка, x = ")),
                    float(input("Начальная точка, y = ")),
                )
                if not (isfinite(start.x) and isfinite(start.y)):
                    raise ValueError("Координаты начальной точки должны быть конечными числами.")

                direction = Vector2D(
                    float(input("Направление, x = ")),
                    float(input("Направление, y = ")),
                )
                if not (isfinite(direction.x) and isfinite(direction.y)):
                    raise ValueError("Компоненты направления должны быть конечными числами.")
            except ValueError as error:
                print(f"Введите параметры траектории заново. {error}")
            else:
                return LinearTrajectory(start, direction)
>>>>>>> origin/master
