from math import hypot


class Vector2D:
    DIMENSION = 2

    def __init__(self, x: float, y: float) -> None:
        self._x = x
        self._y = y

    @property
    def x(self) -> float:
        return self._x

    @property
    def y(self) -> float:
        return self._y

    @classmethod
    def from_points(cls, start, end):
        return cls(end[0] - start[0], end[1] - start[1])

    def __repr__(self) -> str:
        return f"Vector2D({self.x}, {self.y})"

    def __add__(self, other):
        return Vector2D(self.x + other.x, self.y + other.y)

    def __mul__(self, factor):
        return Vector2D(self.x * factor, self.y * factor)

    def __rmul__(self, factor):
        return self * factor

    def __abs__(self) -> float:
        return hypot(self.x, self.y)

    def dot(self, other) -> float:
        return self.x * other.x + self.y * other.y

    def __matmul__(self, other) -> float:
        return self.dot(other)

    @staticmethod
    def _normalize_index(key, size: int) -> int:
        if isinstance(key, int):
            if -size <= key < size:
                return key % size
            raise IndexError("Индекс за границами вектора")
        if isinstance(key, str):
            return {"x": 0, "y": 1}[key]
        raise TypeError("Нужен целый индекс или имя координаты")

    def __getitem__(self, key) -> float:
        index = self._normalize_index(key, self.DIMENSION)
        return (self.x, self.y)[index]

    def __setitem__(self, key, value: float) -> None:
        index = self._normalize_index(key, self.DIMENSION)
        if index == 0:
            self._x = value
        else:
            self._y = value
