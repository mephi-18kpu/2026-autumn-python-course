from math import pi


class Shape:
    """Геометрическая фигура, для которой можно вычислить площадь."""

    def area(self) -> float:
        """Запросить площадь у конкретного подкласса."""
        raise NotImplementedError("Подкласс должен определить метод area()")

    def __str__(self) -> str:
        """Вернуть имя типа фигуры."""
        return type(self).__name__


class Rectangle(Shape):
    """Прямоугольник с заданными шириной и высотой."""

    def __init__(self, width: float, height: float) -> None:
        if not (width > 0 and height > 0):
            raise ValueError("Ширина и высота должны быть положительными")

        self._shirina: float = width
        self._vysota: float = height

    def area(self) -> float:
        """Вернуть площадь прямоугольника."""
        return self._shirina * self._vysota

    def __str__(self) -> str:
        """Вернуть имя типа и размеры прямоугольника."""
        imya_tipa = super().__str__()
        return f"{imya_tipa} ({self._shirina} × {self._vysota})"


class Circle(Shape):
    """Круг с заданным радиусом."""

    def __init__(self, radius: float) -> None:
        if not radius > 0:
            raise ValueError("Радиус должен быть положительным")

        self._radius: float = radius

    def area(self) -> float:
        """Вернуть площадь круга."""
        return pi * self._radius ** 2

    def __str__(self) -> str:
        """Вернуть имя типа и радиус круга."""
        imya_tipa = super().__str__()
        return f"{imya_tipa} (радиус {self._radius})"


class Triangle(Shape):
    """Треугольник с заданными основанием и высотой."""

    def __init__(self, base: float, height: float) -> None:
        if not (base > 0 and height > 0):
            raise ValueError("Основание и высота должны быть положительными")

        self._osnovanie: float = base
        self._vysota: float = height

    def area(self) -> float:
        """Вернуть площадь треугольника."""
        return 0.5 * self._osnovanie * self._vysota

    def __str__(self) -> str:
        """Вернуть имя типа и размеры треугольника."""
        imya_tipa = super().__str__()
        return f"{imya_tipa} (основание {self._osnovanie}, высота {self._vysota})"


def print_all_areas(shapes: list[Shape]) -> None:
    """Вывести строковое представление и площадь каждой фигуры."""
    for figura in shapes:
        print(f"{figura} — площадь {figura.area()}")


spisok_figur: list[Shape] = [
    Rectangle(3, 4),
    Circle(1),
    Triangle(6, 4),
]

print_all_areas(spisok_figur)
