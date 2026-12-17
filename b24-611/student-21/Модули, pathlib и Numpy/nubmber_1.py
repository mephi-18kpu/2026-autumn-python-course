from pathlib import Path
import numpy as np

script_directory = Path(__file__).resolve().parent
data_directory = script_directory / "data" / "series"
results_directory = script_directory / "results"
results_directory.mkdir(exist_ok=True)

threshold = float(input("Введите порог: "))

files = sorted(
    path
    for path in data_directory.iterdir()
    if path.is_file() and path.suffix == ".txt"
)

report_lines = [f"Порог: {threshold}", ""]
means = []
stds = []

for path in files:
    values = np.loadtxt(path)

    count = len(values)
    minimum = np.min(values)
    maximum = np.max(values)
    mean = np.mean(values)
    std = np.std(values)
    above_threshold = int(np.count_nonzero(values > threshold))

    means.append(mean)
    stds.append(std)

    report_lines.append(f"{path.name}:")
    report_lines.append(f"  количество: {count}")
    report_lines.append(f"  минимум: {minimum}")
    report_lines.append(f"  максимум: {maximum}")
    report_lines.append(f"  среднее: {mean}")
    report_lines.append(f"  стандартное отклонение: {std}")
    report_lines.append(f"  выше порога: {above_threshold}")
    report_lines.append("")

max_mean_index = int(np.argmax(means))
min_std_index = int(np.argmin(stds))

report_lines.append(
    f"Наибольшее среднее: {files[max_mean_index].name} ({means[max_mean_index]})"
)
report_lines.append(
    f"Наименьшее стандартное отклонение: {files[min_std_index].name} ({stds[min_std_index]})"
)

report_path = results_directory / "series_report.txt"
report_path.write_text("\n".join(report_lines), encoding="utf-8")
