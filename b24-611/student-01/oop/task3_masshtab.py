class Rectangle:
    """Прямоугольник с заданными шириной и высотой."""

    def __init__(self, width: float, height: float) -> None:
        if not (width > 0 and height > 0):
            raise ValueError("Ширина и высота должны быть положительными")

        self._shirina: float = width
        self._vysota: float = height

    def area(self) -> float:
        """Вернуть площадь прямоугольника."""
        return self._shirina * self._vysota

    def perimeter(self) -> float:
        """Вернуть периметр прямоугольника."""
        return 2 * (self._shirina + self._vysota)

    def scale(self, factor: float) -> None:
        """Масштабировать размеры прямоугольника на положительный коэффициент."""
        if not factor > 0:
            raise ValueError("Коэффициент масштабирования должен быть положительным")

        self._shirina *= factor
        self._vysota *= factor


pryamougolnik = Rectangle(3, 4)
pryamougolnik.scale(2)
print("После scale(2):", pryamougolnik.area(), pryamougolnik.perimeter())

try:
    pryamougolnik.scale(0)
except ValueError as oshibka:
    print("Ошибка scale(0):", oshibka)

print("После ошибки:", pryamougolnik.area(), pryamougolnik.perimeter())
