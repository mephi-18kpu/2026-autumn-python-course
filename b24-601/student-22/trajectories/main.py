import matplotlib.pyplot as plt
import math
from trajectories.elliptic import EllipticTrajectoryFactory
from trajectories.hyperbolic import HyperbolicTrajectoryFactory


def build_curve(trajectory, t_min, t_max, steps=100, label=""):
    points = []
    step = (t_max - t_min) / steps

    t = t_min
    while t <= t_max:
        point = trajectory.get_point(t)
        points.append(point)
        t += step

    # Разделяем x и y
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]

    plt.plot(xs, ys, label=label)


def main():
    ellipse = EllipticTrajectoryFactory.from_console()

    hyper_right = HyperbolicTrajectoryFactory.from_console()

    hyper_left = HyperbolicTrajectoryFactory.from_console()

    build_curve(ellipse, 0, 2 * math.pi, label="Эллипс")
    build_curve(hyper_right, -1.5, 1.5, label="Гипербола (правая)")
    build_curve(hyper_left, -1.5, 1.5, label="Гипербола (левая)")

    plt.legend()
    plt.grid(True)
    plt.axis('equal')
    plt.show()


if __name__ == "__main__":
    main()