import numpy as np
import matplotlib.pyplot as plt


def compute_accel(vx: float, vy: float, g: float, k: float) -> tuple[float, float]:
    return -k * vx, -g - k * vy


def simulate_flight(
    v0: float = 50.0,
    angle_deg: float = 45.0,
    g: float = 9.81,
    drag_k: float = 0.01,
    dt: float = 0.001,
    t_limit: float = 30.0,
) -> dict[str, np.ndarray]:
    steps = int(t_limit / dt) + 1
    theta = np.deg2rad(angle_deg)

    t = np.zeros(steps)
    x = np.zeros(steps)
    y = np.zeros(steps)
    vx = np.zeros(steps)
    vy = np.zeros(steps)
    ax = np.zeros(steps)
    ay = np.zeros(steps)

    vx[0] = v0 * np.cos(theta)
    vy[0] = v0 * np.sin(theta)
    ax[0], ay[0] = compute_accel(vx[0], vy[0], g, drag_k)

    count = 1
    for i in range(steps - 1):
        vx[i + 1] = vx[i] + dt * ax[i]
        vy[i + 1] = vy[i] + dt * ay[i]

        x[i + 1] = x[i] + dt * vx[i]
        y[i + 1] = y[i] + dt * vy[i]
        t[i + 1] = t[i] + dt

        ax[i + 1], ay[i + 1] = compute_accel(vx[i + 1], vy[i + 1], g, drag_k)
        count = i + 2

        if y[i + 1] < 0.0:
            break

    vx_cut, vy_cut = vx[:count], vy[:count]
    ax_cut, ay_cut = ax[:count], ay[:count]

    return {
        "t": t[:count],
        "x": x[:count],
        "y": y[:count],
        "vx": vx_cut,
        "vy": vy_cut,
        "ax": ax_cut,
        "ay": ay_cut,
        "speed": np.hypot(vx_cut, vy_cut),
        "accel": np.hypot(ax_cut, ay_cut),
    }


def print_summary(
    data: dict[str, np.ndarray],
    v0: float,
    angle_deg: float,
    drag_k: float,
    dt: float,
) -> None:
    impact_angle = np.rad2deg(np.arctan2(data["vy"][-1], data["vx"][-1]))
    lines = [
        f"Начальная скорость : {v0:.3f} м/с",
        f"Угол к горизонту   : {angle_deg:.3f}°",
        f"Коэф. сопротивления k = {drag_k} 1/с",
        f"Шаг дискретизации Δt = {dt} с",
        f"Время полёта       : {data['t'][-1]:.4f} с",
        f"Дальность полёта   : {data['x'][-1]:.4f} м",
        f"Максимальная высота: {data['y'].max():.4f} м",
        f"Скорость в конце   : {data['speed'][-1]:.4f} м/с",
        f"Угол падения       : {impact_angle:.3f}°",
    ]
    print("\n".join(lines))


def plot_results(data: dict[str, np.ndarray]) -> None:
    t = data["t"]
    fig, axes = plt.subplots(2, 2, figsize=(12, 9))

    panels = [
        (
            axes[0, 0],
            [(data["x"], data["y"], "b-", {"lw": 2})],
            "x, м",
            "y, м",
            "Траектория y(x)",
            False,
        ),
        (
            axes[0, 1],
            [
                (t, data["x"], "g-", {"label": "x(t)"}),
                (t, data["y"], "r-", {"label": "y(t)"}),
            ],
            "t, с",
            "координата, м",
            "Зависимости x(t) и y(t)",
            True,
        ),
        (
            axes[1, 0],
            [
                (t, data["vx"], "", {"label": "vx(t)"}),
                (t, data["vy"], "", {"label": "vy(t)"}),
                (t, data["speed"], "k--", {"label": "|v(t)|"}),
            ],
            "t, с",
            "скорость, м/с",
            "Скорости",
            True,
        ),
        (
            axes[1, 1],
            [
                (t, data["ax"], "", {"label": "ax(t)"}),
                (t, data["ay"], "", {"label": "ay(t)"}),
                (t, data["accel"], "k--", {"label": "|a(t)|"}),
            ],
            "t, с",
            "ускорение, м/с²",
            "Ускорения",
            True,
        ),
    ]

    for ax_obj, curves, xlabel, ylabel, title, show_legend in panels:
        for xs, ys, style, kwargs in curves:
            if style:
                ax_obj.plot(xs, ys, style, **kwargs)
            else:
                ax_obj.plot(xs, ys, **kwargs)
        ax_obj.set_xlabel(xlabel)
        ax_obj.set_ylabel(ylabel)
        ax_obj.set_title(title)
        if show_legend:
            ax_obj.legend()
        ax_obj.grid(True, alpha=0.4)

    plt.tight_layout()
    plt.show()


def main() -> None:
    params = {
        "v0": 50.0,
        "angle_deg": 45.0,
        "g": 9.81,
        "drag_k": 0.01,
        "dt": 0.001,
        "t_limit": 30.0,
    }
    results = simulate_flight(**params)
    print_summary(
        results,
        v0=params["v0"],
        angle_deg=params["angle_deg"],
        drag_k=params["drag_k"],
        dt=params["dt"],
    )
    plot_results(results)


if __name__ == "__main__":
    main()
