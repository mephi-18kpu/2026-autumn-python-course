class Shape:
    """Геометрическая фигура, для которой можно вычислить площадь."""

    def area(self) -> float:
        """Запросить площадь у конкретного подкласса."""
        raise NotImplementedError("Подкласс должен определить метод area()")

    def __str__(self) -> str:
        """Вернуть имя типа фигуры."""
        return type(self).__name__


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


treugolnik = Triangle(6, 4)
print(treugolnik)
print(treugolnik.area())
