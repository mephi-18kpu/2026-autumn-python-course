from pathlib import Path
import numpy as np

script_directory = Path(__file__).resolve().parent
data_directory = script_directory / "data" / "angles"
results_directory = script_directory / "results" / "angles"
results_directory.mkdir(parents=True, exist_ok=True)

files = sorted(
    path
    for path in data_directory.iterdir()
    if path.is_file() and path.suffix == ".txt"
)

report_lines = []
max_count = -1
max_count_file = ""

for path in files:
    degrees = np.loadtxt(path)
    radians = np.deg2rad(degrees)

    sin_values = np.sin(radians)
    cos_values = np.cos(radians)

    sin_path = results_directory / f"{path.stem}_sin.txt"
    cos_path = results_directory / f"{path.stem}_cos.txt"

    np.savetxt(sin_path, sin_values)
    np.savetxt(cos_path, cos_values)

    max_angle = np.max(degrees)
    count_sin_above = int(np.count_nonzero(sin_values > 0.6))

    report_lines.append(f"{path.name}:")
    report_lines.append(f"  наибольший угол: {max_angle}")
    report_lines.append(f"  синус > 0.6: {count_sin_above}")
    report_lines.append("")

    if count_sin_above > max_count:
        max_count = count_sin_above
        max_count_file = path.name

report_lines.append(
    f"Больше всего углов с синусом > 0.6: {max_count_file} ({max_count})"
)

report_path = script_directory / "results" / "angles_report.txt"
report_path.write_text("\n".join(report_lines), encoding="utf-8")
