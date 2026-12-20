import math

import numpy as np
from numpy.typing import NDArray

from .type_aliases import Integrand


def _check_nodes(nodes: NDArray[np.float64]) -> NDArray[np.float64]:
    if nodes.ndim != 1 or nodes.size < 2:
        raise ValueError("Нужен одномерный массив минимум из двух узлов.")
    widths = np.diff(nodes)
    if np.any(widths <= 0):
        raise ValueError("Узлы сетки должны строго возрастать.")
    return widths


def integrate_left_rectangles(
    nodes: NDArray[np.float64],
    function: Integrand,
) -> float:
    widths = _check_nodes(nodes)
    return math.fsum(
        float(w) * function(float(x)) for w, x in zip(widths, nodes[:-1])
    )


def integrate_right_rectangles(
    nodes: NDArray[np.float64],
    function: Integrand,
) -> float:
    widths = _check_nodes(nodes)
    return math.fsum(
        float(w) * function(float(x)) for w, x in zip(widths, nodes[1:])
    )


def integrate_midpoint_rectangles(
    nodes: NDArray[np.float64],
    function: Integrand,
) -> float:
    widths = _check_nodes(nodes)
    return math.fsum(
        float(w) * function(float(left + right) / 2.0)
        for w, left, right in zip(widths, nodes[:-1], nodes[1:])
    )
