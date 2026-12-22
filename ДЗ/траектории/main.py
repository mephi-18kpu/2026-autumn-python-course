"""Самостоятельная работа по построению траекторий.

1. Вызовите LinearTrajectoryFactory().from_console(), чтобы создать прямую
   по начальной точке и направлению, введённым в консоли.
2. Напишите общую функцию построения. Задайте в main.py диапазон значений t
   и число точек. Для каждого t вызовите trajectory(t), соберите координаты
   и передайте их в Matplotlib.
3. Реализуйте эллипс и гиперболу вместе с фабриками в отдельных модулях
   пакета trajectories. В каждой фабрике определите метод from_console().
4. Подключите новые фабрики и постройте все три кривые общей функцией.
   Сверьте точки с примерами из конспекта.
"""

# System imports

# External imports
import numpy as np
import matplotlib.pyplot as plt

# User imports
from trajectories import (
    LinearTrajectoryFactory,
    EllipticTrajectoryFactory,
    HyperbolicTrajectoryFactory,
    HyperbolicTrajectory,
)

#############################################


def build_points(trajectory, t_start: float, t_end: float, point_count: int):
    """Собрать координаты точек траектории для диапазона t.

    Args:
        trajectory: Объект траектории, вызываемый как trajectory(t).
        t_start: Начальное значение параметра t.
        t_end: Конечное значение параметра t.
        point_count: Число точек.

    Returns:
        Кортеж списков (xs, ys).
    """
    if point_count < 2:
        raise ValueError("Число точек должно быть не меньше 2.")

    ts = np.linspace(t_start, t_end, point_count)

    xs: list[float] = []
    ys: list[float] = []
    for t in ts:
        point = trajectory(float(t))
        xs.append(point.x)
        ys.append(point.y)

    return xs, ys


def plot_trajectory(
    ax,
    trajectory,
    t_start: float,
    t_end: float,
    point_count: int,
    label: str,
) -> None:
    """Построить одну траекторию на заданных осях Matplotlib."""
    xs, ys = build_points(trajectory, t_start, t_end, point_count)
    ax.plot(xs, ys, label=label)


def main() -> None:
    """Создать три траектории из консоли и построить их."""
    print("Прямая:")
    linear = LinearTrajectoryFactory().from_console()

    print("\nЭллипс:")
    ellipse = EllipticTrajectoryFactory().from_console()

    print("\nГипербола:")
    hyperbola = HyperbolicTrajectoryFactory().from_console()

    # Вторая ветвь гиперболы — на тех же полуосях, но с противоположным знаком.
    hyperbola_other = HyperbolicTrajectory(hyperbola.a, hyperbola.b, -hyperbola.branch)

    figure, ax = plt.subplots()

    # Для каждой кривой задаётся свой диапазон t.
    plot_trajectory(ax, linear, 0.0, 3.0, 100, "Прямая")
    plot_trajectory(ax, ellipse, 0.0, 2.0 * np.pi, 400, "Эллипс")
    plot_trajectory(ax, hyperbola, -1.5, 1.5, 400, "Гипербола (введённая ветвь)")
    plot_trajectory(ax, hyperbola_other, -1.5, 1.5, 400, "Гипербола (другая ветвь)")

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Траектории")
    ax.grid(True)
    ax.axis("equal")
    ax.legend()

    plt.show()


if __name__ == "__main__":
    main()