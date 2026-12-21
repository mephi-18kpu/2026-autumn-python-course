"""Построить параметрические кривые на плоскости."""

# System imports
import operator
from abc import ABC, abstractmethod
from math import cos, cosh, hypot, pi, sin, sinh
from types import NotImplementedType

# External imports
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.axes import Axes


class Vector2D:
    """Двумерный вектор с доступом к компонентам по имени и по индексу."""

    DIMENSION = 2

    def __init__(self, x: float, y: float) -> None:
        self._x: float = x
        self._y: float = y

    @classmethod
    def from_points(cls, start: tuple[float, float], end: tuple[float, float]) -> "Vector2D":
        start_x, start_y = start
        end_x, end_y = end
        return cls(end_x - start_x, end_y - start_y)

    @property
    def x(self) -> float:
        return self._x

    @property
    def y(self) -> float:
        return self._y

    def __getitem__(self, index: int) -> float:
        index = self._normalize_index(index, Vector2D.DIMENSION)
        if index == 0:
            return self._x
        return self._y

    def __setitem__(self, index: int, value: float) -> None:
        index = self._normalize_index(index, Vector2D.DIMENSION)
        if index == 0:
            self._x = value
        else:
            self._y = value

    def __repr__(self) -> str:
        return f"Vector2D({self._x!r}, {self._y!r})"

    def __add__(self, other: "Vector2D") -> "Vector2D | NotImplementedType":
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self._x + other._x, self._y + other._y)

    def __mul__(self, scalar: float) -> "Vector2D | NotImplementedType":
        if not isinstance(scalar, (int, float)):
            return NotImplemented
        return Vector2D(self._x * scalar, self._y * scalar)

    def __rmul__(self, scalar: float) -> "Vector2D | NotImplementedType":
        return self.__mul__(scalar)

    def __abs__(self) -> float:
        return hypot(self._x, self._y)

    def dot(self, other: "Vector2D") -> float:
        return self._x * other._x + self._y * other._y

    def __matmul__(self, other: "Vector2D") -> float | NotImplementedType:
        if not isinstance(other, Vector2D):
            return NotImplemented
        return self.dot(other)

    @staticmethod
    def _normalize_index(index: int, size: int) -> int:
        index = operator.index(index)
        if index < 0:
            index += size
        if not 0 <= index < size:
            raise IndexError("Индекс компоненты вне диапазона")
        return index


class Trajectory(ABC):
    @abstractmethod
    def __call__(self, t: float) -> Vector2D:
        ...


class LinearTrajectory(Trajectory):
    def __init__(self, start: Vector2D, direction: Vector2D) -> None:
        self._start: Vector2D = start
        self._direction: Vector2D = direction

    def __call__(self, t: float) -> Vector2D:
        return self._start + t * self._direction


class EllipticTrajectory(Trajectory):
    """Эллиптическая траектория: x = x0 + a*cos(t), y = y0 + b*sin(t)."""

    def __init__(self, a: float, b: float, center: Vector2D | None = None) -> None:
        if a <= 0 or b <= 0:
            raise ValueError("Полуоси a и b должны быть положительными.")
        self._a: float = a
        self._b: float = b
        self._center: Vector2D = center if center is not None else Vector2D(0.0, 0.0)

    def __call__(self, t: float) -> Vector2D:
        offset = Vector2D(self._a * cos(t), self._b * sin(t))
        return self._center + offset


class HyperbolicTrajectory(Trajectory):
    """Гиперболическая траектория: x = s*a*cosh(t), y = b*sinh(t)."""

    def __init__(self, a: float, b: float, branch: int = 1) -> None:
        if a <= 0 or b <= 0:
            raise ValueError("Параметры a и b должны быть положительными.")
        if branch not in (-1, 1):
            raise ValueError("Знак ветви должен быть 1 или -1.")
        self._a: float = a
        self._b: float = b
        self._branch: int = branch

    def __call__(self, t: float) -> Vector2D:
        return Vector2D(self._branch * self._a * cosh(t), self._b * sinh(t))


class TrajectoryFactory(ABC):
    @classmethod
    @abstractmethod
    def from_console(cls) -> Trajectory:
        ...


class LinearTrajectoryFactory(TrajectoryFactory):
    @classmethod
    def from_console(cls) -> LinearTrajectory:
        start_pos_x = float(input("Введите координату X начала траектории: "))
        start_pos_y = float(input("Введите координату Y начала траектории: "))
        direction_x = float(input("Введите координату X вектора направления: "))
        direction_y = float(input("Введите координату Y вектора направления: "))

        return LinearTrajectory(
            Vector2D(start_pos_x, start_pos_y),
            Vector2D(direction_x, direction_y),
        )


class EllipticTrajectoryFactory(TrajectoryFactory):
    @classmethod
    def from_console(cls) -> EllipticTrajectory:
        center_x = float(input("Введите координату X центра эллипса: "))
        center_y = float(input("Введите координату Y центра эллипса: "))
        a = float(input("Введите полуось a (> 0): "))
        b = float(input("Введите полуось b (> 0): "))
        return EllipticTrajectory(a, b, center=Vector2D(center_x, center_y))


class HyperbolicTrajectoryFactory(TrajectoryFactory):
    @classmethod
    def from_console(cls) -> HyperbolicTrajectory:
        a = float(input("Введите параметр a (> 0): "))
        b = float(input("Введите параметр b (> 0): "))
        branch = int(input("Введите знак ветви (1 для правой, -1 для левой): "))
        return HyperbolicTrajectory(a, b, branch=branch)


def plot_trajectory(
    ax: Axes,
    trajectory: Trajectory,
    t_start: float,
    t_end: float,
    label: str,
    num_points: int = 300,
) -> None:
    """Вычислить точки траектории на [t_start, t_end] и построить график."""
    t_values = np.linspace(t_start, t_end, num_points)
    points = [trajectory(float(t)) for t in t_values]
    xs = [p.x for p in points]
    ys = [p.y for p in points]
    ax.plot(xs, ys, label=label)


def main() -> None:
    # 1. Быстрая проверка по контрольным точкам из задания
    print("Контрольные точки:")
    e_check = EllipticTrajectory(3.0, 2.0, center=Vector2D(2.0, 1.0))
    print("Эллипс при t=0:", e_check(0.0))          # Vector2D(5.0, 1.0)
    h_right = HyperbolicTrajectory(3.0, 2.0, branch=1)
    h_left = HyperbolicTrajectory(3.0, 2.0, branch=-1)
    print("Гипербола (правая) при t=0:", h_right(0.0))  # Vector2D(3.0, 0.0)
    print("Гипербола (левая) при t=0:", h_left(0.0))    # Vector2D(-3.0, 0.0)

    # 2. Ввод параметров из консоли через фабрики
    print("\n--- Прямая ---")
    linear = LinearTrajectoryFactory.from_console()

    print("\n--- Эллипс ---")
    elliptic = EllipticTrajectoryFactory.from_console()

    print("\n--- Гипербола ---")
    hyperbolic = HyperbolicTrajectoryFactory.from_console()

    # 3. Построение всех трёх кривых одной функцией
    fig, ax = plt.subplots(figsize=(8, 6))
    plot_trajectory(ax, linear, 0.0, 3.0, label="Прямая")
    plot_trajectory(ax, elliptic, 0.0, 2 * pi, label="Эллипс")
    plot_trajectory(ax, hyperbolic, -1.5, 1.5, label="Гипербола")

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Параметрические траектории")
    ax.set_aspect("equal", adjustable="datalim")
    ax.grid(True)
    ax.legend()
    plt.show()


if __name__ == "__main__":
    main()
