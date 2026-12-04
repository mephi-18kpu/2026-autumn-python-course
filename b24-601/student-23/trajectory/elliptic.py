
import math
from base_trajectory import Trajectory, TrajectoryFactory
from vector import Vector2D


class EllipticTrajectory(Trajectory):

    def __init__(self, a: float, b: float, center: Vector2D = None):
        # Проверка: полуоси должны быть положительными
        if a <= 0 or b <= 0:
            raise ValueError("Полуоси a и b должны быть строго положительными")

        self._a = float(a)
        self._b = float(b)
        # Если центр не передан, используем начало координат
        self._center = center if center is not None else Vector2D(0.0, 0.0)

    def __call__(self, t: float, *args, **kwargs) -> Vector2D:

        x = self._center.x + self._a * math.cos(t)
        y = self._center.y + self._b * math.sin(t)
        return Vector2D(x, y)


class EllipticTrajectoryFactory(TrajectoryFactory):


    @classmethod
    def from_console(cls) -> Trajectory:

        print("=== Создание Эллипса ===")

        # Читаем координаты центра
        x0 = float(input("Введите координату x центра: "))
        y0 = float(input("Введите координату y центра: "))
        center = Vector2D(x0, y0)

        # Читаем полуоси
        a = float(input("Введите длину полуоси a (> 0): "))
        b = float(input("Введите длину полуоси b (> 0): "))

        return EllipticTrajectory(a, b, center)
