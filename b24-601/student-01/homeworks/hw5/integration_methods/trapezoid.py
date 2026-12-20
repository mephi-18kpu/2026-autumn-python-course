import math

import numpy as np
from numpy.typing import NDArray

from .type_aliases import Integrand


def integrate_trapezoid(
    nodes: NDArray[np.float64],
    function: Integrand,
) -> float:
    if nodes.ndim != 1 or nodes.size < 2:
        raise ValueError("Нужен одномерный массив минимум из двух узлов.")
    if np.any(np.diff(nodes) <= 0):
        raise ValueError("Узлы сетки должны строго возрастать.")

    values = [function(float(x)) for x in nodes]
    return math.fsum(
        float(b - a) * (fa + fb) / 2.0
        for a, b, fa, fb in zip(nodes[:-1], nodes[1:], values[:-1], values[1:])
    )
