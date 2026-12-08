from math import hypot
from types import NotImplementedType





class Vector2D:

    DIMENSION = 2

    def __init__(self, x: float | int, y: float | int) -> None:
        self._x: float | int = x
        self._y: float | int = y

    @classmethod
    def from_points(
        cls,
        start: tuple[float | int, float | int],
        end: tuple[float | int, float | int],
    ) -> "Vector2D":
        start_x, start_y = start
        end_x, end_y = end
        return cls(end_x - start_x, end_y - start_y)

    @property
    def x(self) -> float | int:
        return self._x

    @property
    def y(self) -> float | int:
        return self._y

    def __getitem__(self, key: int | str) -> float | int:
        index = self._normalize_index(key, Vector2D.DIMENSION)
        if index == 0:
            return self._x
        return self._y

    def __setitem__(self, key: int | str, value: float | int) -> None:
        index = self._normalize_index(key, Vector2D.DIMENSION)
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

    def __mul__(self, scalar: float | int) -> "Vector2D | NotImplementedType":
        if not isinstance(scalar, (int, float)):
            return NotImplemented
        return Vector2D(self._x * scalar, self._y * scalar)

    def __rmul__(self, scalar: float | int) -> "Vector2D | NotImplementedType":
        return self.__mul__(scalar)

    def __abs__(self) -> float:
        return hypot(self._x, self._y)

    def dot(self, other: "Vector2D") -> float | int:
        return self._x * other._x + self._y * other._y

    def __matmul__(self, other: "Vector2D") -> float | int | NotImplementedType:
        if not isinstance(other, Vector2D):
            return NotImplemented
        return self.dot(other)

    @staticmethod
    def _normalize_index(key: int | str, size: int) -> int:
        if isinstance(key, str):
            if key == "x":
                index = 0
            elif key == "y":
                index = 1
            else:
                raise KeyError(f"У вектора есть только компоненты x и y. Получен ключ {key!r}")
        elif isinstance(key, int):
            index = key
        else:
            raise TypeError("Ключ должен быть целым индексом или именем компоненты")
        if index < 0:
            index += size
        if not 0 <= index < size:
            raise IndexError("Индекс компоненты вне диапазона")
        return index


def main() -> None:
    v = Vector2D.from_points((1, 2), (4, 6))
    w = Vector2D(1, 2)

    print(repr(v))
    print(v + w)
    print(v * 2)
    print(2 * v)
    print(abs(v))
    print(v.dot(w))
    print(v @ w)

    print(v[-1])
    v[-1] = 7
    print(v.y)

    v["x"] = 2
    print(v["x"])


if __name__ == "__main__":
    main()
