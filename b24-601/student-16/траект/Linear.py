from __future__ import annotations

from math import isfinite

from vector2d import Vector2D
from .base import Trajectory, TrajectoryFactory


def _ensure_finite_vector(vec: Vector2D, label: str) -> Vector2D:
    if not isinstance(vec, Vector2D):
        raise TypeError(f"{label} должен быть экземпляром Vector2D.")
    if not (isfinite(vec.x) and isfinite(vec.y)):
        raise ValueError(f"{label}: координаты должны быть конечными числами.")
    return vec


class LinearTrajectory(Trajectory):
    def __init__(self, start: Vector2D, direction: Vector2D) -> None:
        self._start = _ensure_finite_vector(start, "Начальная точка")
        self._direction = _ensure_finite_vector(direction, "Направление")
        if abs(self._direction) == 0.0:
            raise ValueError("Вектор направления не должен быть нулевым.")

    @property
    def start(self) -> Vector2D:
        return self._start

    @property
    def direction(self) -> Vector2D:
        return self._direction

    def __call__(self, t: float) -> Vector2D:
        if isinstance(t, bool) or not isinstance(t, (int, float)) or not isfinite(t):
            raise ValueError("Параметр t должен быть конечным числом.")
        return self._start + t * self._direction

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(start={self._start!r}, "
            f"direction={self._direction!r})"
        )


class LinearTrajectoryFactory(TrajectoryFactory):
    @staticmethod
    def _read_vector(prompt_prefix: str) -> Vector2D:
        raw_x = input(f"{prompt_prefix}, x = ").strip().replace(",", ".")
        raw_y = input(f"{prompt_prefix}, y = ").strip().replace(",", ".")
        return _ensure_finite_vector(
            Vector2D(float(raw_x), float(raw_y)),
            prompt_prefix,
        )

    def from_console(self) -> LinearTrajectory:
        while True:
            try:
                start = self._read_vector("Начальная точка")
                direction = self._read_vector("Направление")
                return LinearTrajectory(start, direction)
            except ValueError as error:
                print(f"Введите параметры траектории заново. {error}")
