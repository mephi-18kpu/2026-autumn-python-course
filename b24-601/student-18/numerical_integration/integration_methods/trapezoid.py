import numpy as np
from numpy.typing import NDArray


from .type_aliases import Integrand

def integrate_trapezoid(
    nodes: NDArray[np.float64], function: Integrand
) -> float:
    """Вычисляет интеграл как сумму площадей трапеций."""
    if nodes.ndim != 1 or len(nodes) < 2:
        raise ValueError("Нужен одномерный массив из двух или более узлов.")

    h = nodes[1] - nodes[0]
    total = (function(float(nodes[0])) + function(float(nodes[-1]))) / 2
    total += sum(function(float(x)) for x in nodes[1:-1])
    return float(h * total)
