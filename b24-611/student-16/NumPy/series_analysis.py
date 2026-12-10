from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

# Папка numpy, в которой лежит скрипт series_analysis.py
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "series"
RESULTS_DIR = BASE_DIR / "results"

if not DATA_DIR.is_dir():
    raise FileNotFoundError(f"Папка с данными не найдена: {DATA_DIR}")

RESULTS_DIR.mkdir(parents=True, exist_ok=True)

files = sorted(
    (
        file for file in DATA_DIR.iterdir()
        if file.is_file() and file.suffix == ".txt"
    ),
    key=lambda file: file.name
)

if not files:
    raise ValueError(f"В папке {DATA_DIR} нет файлов .txt")

report_data = []

fig, ax = plt.subplots(figsize=(10, 6))

for file in files:
    if file.stat().st_size == 0:
        print(f"Предупреждение: файл {file.name} пуст.")
        continue

    try:
        series = np.loadtxt(file, ndmin=1)
    except ValueError as error:
        print(f"Ошибка чтения {file.name}: {error}")
        continue

    if series.ndim != 1 or series.size == 0:
        print(f"Предупреждение: некорректные данные в {file.name}.")
        continue

    if not np.all(np.isfinite(series)):
        print(f"Предупреждение: файл {file.name} содержит NaN или Inf.")
        continue

    count = series.size
    min_val = np.min(series)
    max_val = np.max(series)
    mean_val = np.mean(series)
    std_val = np.std(series)
    above_mean_count = int(np.sum(series > mean_val))

    report_data.append({
        "name": file.name,
        "count": count,
        "min": min_val,
        "max": max_val,
        "mean": mean_val,
        "std": std_val,
        "above_mean": above_mean_count
    })

    indices = np.arange(count)
    ax.plot(indices, series, label=file.name)

if not report_data:
    raise ValueError("Не удалось обработать ни один файл с сериями")

max_mean_file = max(report_data, key=lambda item: item["mean"])
min_std_file = min(report_data, key=lambda item: item["std"])

ax.set_title("Сравнение числовых серий")
ax.set_xlabel("Индекс элемента")
ax.set_ylabel("Значение")
ax.grid(True)
ax.legend()

fig.tight_layout()
plot_path = RESULTS_DIR / "series.png"
fig.savefig(plot_path, dpi=150)
plt.close(fig)

report_path = RESULTS_DIR / "series_report.txt"

with report_path.open("w", encoding="utf-8") as report:
    report.write("Анализ числовых серий\n")
    report.write("=" * 45 + "\n\n")

    for item in report_data:
        report.write(f"Файл: {item['name']}\n")
        report.write(f"Количество значений: {item['count']}\n")
        report.write(f"Минимум: {item['min']:.4f}\n")
        report.write(f"Максимум: {item['max']:.4f}\n")
        report.write(f"Среднее: {item['mean']:.4f}\n")
        report.write(f"Стандартное отклонение: {item['std']:.4f}\n")
        report.write(f"Количество значений выше среднего: {item['above_mean']}\n")
        report.write("-" * 45 + "\n")

    report.write("\nИтоги:\n")
    report.write(
        f"Наибольшее среднее в файле: {max_mean_file['name']} "
        f"({max_mean_file['mean']:.4f})\n"
    )
    report.write(
        f"Наименьшее стандартное отклонение в файле: {min_std_file['name']} "
        f"({min_std_file['std']:.4f})\n"
    )

print("Анализ успешно завершён!")
print(f"Отчёт обновлён: {report_path}")
print(f"График обновлён: {plot_path}")
