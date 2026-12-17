from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

data_dir = Path("data/angles")
results_dir = Path("results/angles")
results_dir.mkdir(parents=True, exist_ok=True)

files = sorted(
    p for p in data_dir.iterdir() if p.is_file() and p.suffix == ".txt"
)

report_lines = []
max_sin_gt_count = -1
max_sin_gt_file = ""

for path in files:
    degrees = np.loadtxt(path)
    radians = np.deg2rad(degrees)
    sin_values = np.sin(radians)
    cos_values = np.cos(radians)

    stem = path.stem
    sin_path = results_dir / f"{stem}_sin.txt"
    cos_path = results_dir / f"{stem}_cos.txt"

    np.savetxt(sin_path, sin_values)
    np.savetxt(cos_path, cos_values)

    max_angle = np.max(degrees)
    sin_gt_count = int(np.sum(sin_values > 0.6))

    report_lines.append(
        f"{path.name}: max_angle={max_angle}, sin_gt_0.6={sin_gt_count}"
    )

    if sin_gt_count > max_sin_gt_count:
        max_sin_gt_count = sin_gt_count
        max_sin_gt_file = path.name

    grid_deg = np.linspace(0, 180, 1000)
    grid_rad = np.deg2rad(grid_deg)

    fig, ax = plt.subplots()
    ax.plot(grid_deg, np.sin(grid_rad), label="sin")
    ax.plot(grid_deg, np.cos(grid_rad), label="cos")
    ax.scatter(degrees, sin_values, label="sin (данные)")
    ax.scatter(degrees, cos_values, label="cos (данные)")

    ax.set_xlabel("Угол, градусы")
    ax.set_ylabel("Значение")
    ax.set_title(f"Тригонометрия: {path.name}")
    ax.grid(True)
    ax.legend()

    fig.savefig(results_dir / f"{stem}.png")
    plt.close(fig)

report_lines.append("")
report_lines.append(
    f"Файл с наибольшим количеством sin > 0.6: {max_sin_gt_file} "
    f"({max_sin_gt_count})"
)

report_path = results_dir.parent / "angles_report.txt"
report_path.write_text("\n".join(report_lines), encoding="utf-8")
