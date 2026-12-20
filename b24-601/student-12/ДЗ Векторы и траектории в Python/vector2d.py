class Vector2D:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector2D(self.x + other.x, self.y + other.y)

    def __mul__(self, number):
        return Vector2D(self.x * number, self.y * number)

    # Этот метод нужен для записи 2 * v, когда число стоит слева.
    def __rmul__(self, number):
        return self * number

    def __repr__(self):
        return f"Vector2D({self.x}, {self.y})"
