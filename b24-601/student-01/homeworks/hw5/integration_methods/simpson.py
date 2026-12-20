import math

import numpy as np
from numpy.typing import NDArray

from .type_aliases import Integrand


def integrate_simpson(
    nodes: NDArray[np.float64],
    function: Integrand,
) -> float:
    if nodes.ndim != 1 or nodes.size < 3 or nodes.size % 2 == 0:
        raise ValueError(
            "Для метода Симпсона нужен одномерный массив "
            f"из нечётного числа узлов (не меньше трёх), получено {nodes.size}."
        )

    steps = np.diff(nodes)
    if np.any(steps <= 0):
        raise ValueError("Узлы сетки должны строго возрастать.")
    if not np.allclose(steps, steps[0]):
        raise ValueError("Метод Симпсона здесь считает только на равномерной сетке.")

    h = float(nodes[-1] - nodes[0]) / (nodes.size - 1)
    values = [function(float(x)) for x in nodes]
    odd = math.fsum(values[1:-1:2])
    even = math.fsum(values[2:-1:2])
    return h / 3.0 * (values[0] + 4.0 * odd + 2.0 * even + values[-1])
