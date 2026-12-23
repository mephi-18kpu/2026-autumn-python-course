class Rectangle:
    """Прямоугольник с заданными шириной и высотой."""

    def __init__(self, width: float, height: float) -> None:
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
        """Умножить оба размера прямоугольника на положительный коэффициент."""
        if not factor > 0:
            raise ValueError("Коэффициент масштабирования должен быть положительным")

        self._width *= factor
        self._height *= factor


rect = Rectangle(3, 4)
rect.scale(2)
print("После scale(2):", rect.area(), rect.perimeter())  # 48 и 28

try:
    rect.scale(0)
except ValueError as error:
    print("Ошибка:", error)

print("После scale(0):", rect.area(), rect.perimeter())  # 48 и 28
