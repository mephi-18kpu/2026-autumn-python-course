import numpy as np
from numpy.typing import NDArray


from .type_aliases import Integrand


def integrate_simpson(
    nodes: NDArray[np.float64], function: Integrand
) -> float:
    """Вычисляет интеграл методом парабол на парах интервалов."""
    if nodes.ndim != 1 or len(nodes) < 3 or len(nodes) % 2 == 0:
        raise ValueError("Для метода Симпсона нужно нечётное число узлов >= 3.")

    h = nodes[1] - nodes[0]
    total = function(float(nodes[0])) + function(float(nodes[-1]))
    total += 4 * sum(function(float(x)) for x in nodes[1:-1:2])
    total += 2 * sum(function(float(x)) for x in nodes[2:-1:2])
    return float(h * total / 3)
