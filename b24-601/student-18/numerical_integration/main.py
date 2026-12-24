"""Сравнение погрешностей методов численного интегрирования."""

# External imports
import matplotlib.pyplot as plt
import numpy as np

# User imports
from integration_methods import (
    Integrand,
    IntegrationMethod,
    integrate_left_rectangles,
    integrate_right_rectangles,
    integrate_midpoint_rectangles,
    integrate_trapezoid,
    integrate_simpson,
)

#############################################


def main() -> None:
    function: Integrand = lambda x: float(np.exp(x))
    exact = float(np.e - 1)

    methods: dict[str, IntegrationMethod] = {
        "Левые прямоугольники": integrate_left_rectangles,
        "Правые прямоугольники": integrate_right_rectangles,
        "Средние прямоугольники": integrate_midpoint_rectangles,
        "Трапеции": integrate_trapezoid,
        "Симпсон": integrate_simpson,
    }

    intervals = [4, 8, 16, 32, 64, 128, 256]
    fig, ax = plt.subplots(figsize=(10, 6))

    print(f"Точный интеграл: {exact:.12f}")

    for name, method in methods.items():
        steps = []
        errors = []
        previous_error = None

        print(f"\n{name}")
        print(f"{'n':>4} {'h':>10} {'I_h':>16} {'E(h)':>12} {'E(2h)/E(h)':>12}")

        for n in intervals:
            nodes = np.linspace(0, 1, n + 1, dtype=np.float64)
            h = float(nodes[1] - nodes[0])
            result = method(nodes, function)
            error = abs(result - exact)

            ratio = "-"
            if previous_error is not None and error > 0:
                ratio = f"{previous_error / error:.3f}"

            print(f"{n:4d} {h:10.6f} {result:16.12f} {error:12.4e} {ratio:>12}")
            previous_error = error

            if error > 0:
                steps.append(h)
                errors.append(error)

        ax.loglog(steps, errors, "o-", label=name)

    ax.set_xlabel("Шаг сетки h")
    ax.set_ylabel("Абсолютная погрешность |I_h - I|")
    ax.set_title("Численное интегрирование exp(x) на [0, 1]")
    ax.legend()
    ax.grid(True, which="both", alpha=0.4)
    fig.tight_layout()
    fig.savefig("integration_errors.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
