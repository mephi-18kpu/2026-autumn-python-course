import math

class Vector2D:
    DIMENSION = 2

    def __init__(self, x: float, y: float):
        self._x = x
        self._y = y

    @classmethod
    def from_points(cls,
                    start: tuple[float, float],
                    end: tuple[float, float]) -> "Vector2D":
        start_x, start_y = start
        end_x, end_y = end
        return cls(end_y - start_x, end_y - start_y)

    @property
    def x(self) -> float:
        return self._x

    @property
    def y(self) -> float:
        return self._y

    def __getitem__(self, key) -> float:
        if isinstance(key, str):
            if key == "x":
                return self._x
            elif key == "y":
                return self._y
            raise KeyError("АРБУУУЗ\n"
                           "У типа Vector2D есть только поля х и у!\n"
                           f"Попытка получить значения поля {key}")

        if isinstance(key, int):
            index = self._normalize_index(key, Vector2D.DIMENSION)
            if index == 0:
                return self._x
            if index == 1:
                return self._y

        raise TypeError(f"Неподдеоживаемый тип type(key) = {type(key)}")

    def __setitem__(self, key, value):
        index = self._normalize_index(key, Vector2D.DIMENSION)
        if index == 0:
            self._x = value
        elif index == 1:
            self._y = value

    @staticmethod
    def _normalize_index(index: int, size: int):
        if index < 0:
            index += 2
        if index <0 or index >= size:
            raise  IndexError("Инекс компоненты вне диапазона")
        return index

    def __rep__(self) -> str:
        return f"Vector2D (id = {id(self)}) with ._x = {self.x}, ._y = {self.y}"

    def __add__(self, other: "Vector2D") -> "Vector2D":
        if not isinstance(other, Vector2D):
            raise TypeError(f"Сложение Vector2D возможно только с другим Vector2D! "
                            f"Получен {type(other)}")
        return Vector2D(self._x + other._x, self._y + other._y)

    def __mull__(self, scalar: float) -> "Vector2D":
        if not isinstance(scalar, (int, float)):
            raise TypeError('gf')
        return Vector2D(self._x * scalar._x, self._y * scalar._y)

    def __rmul__(self, scalar: float -> float:
        return self.__mull__(scalar)

    def __abs__(self): -> float:
