"""Самостоятельные задания по ООП: геометрические фигуры."""

# System imports
from math import pi

# External imports

# User imports

#############################################

# Задание 1. Состояние и операции фигур.
#
# Данные для вычисления площади:
#   прямоугольник - ширина и высота (_width, _height);
#   круг          - радиус (_radius).
# Цвет, положение на плоскости и прочие свойства для площади не нужны, это
# абстракция: в модель включены только данные, существенные для задачи.
#
# Две общие операции:
#   area()      - площадь. Прямоугольник использует ширину и высоту
#                 (width * height), круг использует радиус (pi * radius ** 2).
#   perimeter() - периметр. Прямоугольник использует ширину и высоту
#                 (2 * (width + height)), круг использует радиус и возвращает
#                 длину окружности (2 * pi * radius).
#
# Предполагаемый вызов одной операции для обеих фигур:
#   Rectangle(3, 4).area()  -> 12
#   Circle(1).area()        -> 3.141592653589793
# Имя операции одно, формула зависит от типа фигуры.


class Shape:
    """Геометрическая фигура, для которой можно вычислить площадь."""

    def area(self) -> float:
        """Запросить площадь у конкретного подкласса.

        Raises:
            NotImplementedError: Подкласс должен определить метод расчёта площади.
        """
        raise NotImplementedError("Подкласс должен определить метод area()")

    def __str__(self) -> str:
        """Вернуть имя типа фигуры."""
        return type(self).__name__


class Rectangle(Shape):
    """Прямоугольник с заданными шириной и высотой."""

    def __init__(self, width: float, height: float) -> None:
        """Задать размеры прямоугольника.

        Args:
            width: Ширина.
            height: Высота.

        Raises:
            ValueError: Один из размеров не положителен.
        """
        if not (width > 0 and height > 0):
            raise ValueError("Ширина и высота должны быть положительными")

        self._width: float = width
        self._height: float = height

    def area(self) -> float:
        """Вернуть площадь прямоугольника."""
        return self._width * self._height

    def perimeter(self) -> float:
        """Вернуть периметр прямоугольника."""
        return 2 * (self._width + self._height)

    def scale(self, factor: float) -> None:
        """Умножить обе стороны на один коэффициент, сохранив пропорции.

        Args:
            factor: Положительный коэффициент масштабирования.

        Raises:
            ValueError: Коэффициент не положителен. Размеры при этом не меняются.
        """
        # Запись "not factor > 0", а не "factor <= 0": для nan любое сравнение
        # ложно, поэтому "nan <= 0" пропустило бы недопустимый коэффициент.
        if not factor > 0:
            raise ValueError("Коэффициент масштабирования должен быть положительным")

        # Проверка выполнена до присваиваний: при ошибке состояние не меняется.
        self._width *= factor
        self._height *= factor

    def __str__(self) -> str:
        """Вернуть имя типа и размеры прямоугольника."""
        shape_name = super().__str__()
        return f"{shape_name} ({self._width} × {self._height})"


class Circle(Shape):
    """Круг с заданным радиусом."""

    def __init__(self, radius: float) -> None:
        """Задать радиус круга.

        Args:
            radius: Радиус.

        Raises:
            ValueError: Радиус не положителен.
        """
        if not radius > 0:
            raise ValueError("Радиус должен быть положительным")

        self._radius: float = radius

    def area(self) -> float:
        """Вернуть площадь круга."""
        return pi * self._radius ** 2

    def perimeter(self) -> float:
        """Вернуть длину окружности."""
        return 2 * pi * self._radius

    def __str__(self) -> str:
        """Вернуть имя типа и радиус круга."""
        shape_name = super().__str__()
        return f"{shape_name} (радиус {self._radius})"


class Triangle(Shape):
    """Треугольник с заданными основанием и высотой."""

    def __init__(self, base: float, height: float) -> None:
        """Задать основание и высоту треугольника.

        Args:
            base: Основание.
            height: Высота, опущенная на основание.

        Raises:
            ValueError: Основание или высота не положительны.
        """
        if not (base > 0 and height > 0):
            raise ValueError("Основание и высота должны быть положительными")

        self._base: float = base
        self._height: float = height

    def area(self) -> float:
        """Вернуть площадь треугольника: половина произведения основания и высоты."""
        return 0.5 * self._base * self._height

    def __str__(self) -> str:
        """Вернуть имя типа, основание и высоту треугольника."""
        shape_name = super().__str__()
        return f"{shape_name} (основание {self._base}, высота {self._height})"


def print_all_areas(shapes: list[Shape]) -> None:
    """Вывести строку с описанием и площадью для каждой фигуры списка.

    Args:
        shapes: Фигуры любых подклассов Shape.
    """
    for shape in shapes:
        # Конкретную реализацию area() и __str__() выбирает фактический тип
        # объекта shape: функция не проверяет типы и не знает формул.
        print(f"{shape} — площадь {shape.area()}")


print("Задание 1")
print(Rectangle(3, 4).area())  # 12
print(Circle(1).area())  # 3.141592653589793

print("\nЗадание 2")
first_rectangle = Rectangle(2, 6)
second_rectangle = Rectangle(4, 5)
print(first_rectangle.area(), first_rectangle.perimeter())  # 12 16
print(second_rectangle.area(), second_rectangle.perimeter())  # 20 18
# В вызове first_rectangle.perimeter() параметр self получает first_rectangle
# (2 × 6), в вызове second_rectangle.perimeter() - second_rectangle (4 × 5).
# Это тот же метод Rectangle.perimeter, но с разными данными в self.

print("\nЗадание 3")
rectangle = Rectangle(3, 4)
rectangle.scale(2)
print(rectangle.area(), rectangle.perimeter())  # 48 28
try:
    rectangle.scale(0)
except ValueError as error:
    print(f"Ошибка: {error}")
print(rectangle.area(), rectangle.perimeter())  # 48 28: состояние не изменилось

print("\nЗадание 4")
triangle = Triangle(6, 4)
print(triangle)  # Triangle (основание 6, высота 4)
print(triangle.area())  # 12.0

print("\nЗадание 5")
print_all_areas([Rectangle(3, 4), Circle(1)])
print()
print_all_areas([Rectangle(3, 4), Circle(1), Triangle(6, 4)])
