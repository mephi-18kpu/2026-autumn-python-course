from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"

TARGET_SUBDIRS = ["series", "angles"]

if not DATA_DIR.is_dir():
    raise FileNotFoundError(f"Каталог с данными не найден: {DATA_DIR}")

RESULTS_DIR.mkdir(parents=True, exist_ok=True)

all_files_info = []
dir_best_files = {}
total_non_empty_lines = 0

for subdir_name in TARGET_SUBDIRS:
    subdir_path = DATA_DIR / subdir_name

    if not subdir_path.is_dir():
        raise FileNotFoundError(f"Подкаталог не найден: {subdir_path}")

    txt_files = sorted(
        (
            item for item in subdir_path.iterdir()
            if item.is_file() and item.suffix == ".txt"
        ),
        key=lambda item: item.name
    )

    subdir_files_info = []

    for file_path in txt_files:
        raw_text = file_path.read_text(encoding="utf-8")
        
        non_empty_lines = [
            line.strip() for line in raw_text.splitlines() if line.strip()
        ]

        count = len(non_empty_lines)
        first_line = non_empty_lines[0] if count > 0 else "— (файл пуст)"
        last_line = non_empty_lines[-1] if count > 0 else "— (файл пуст)"

        file_record = {
            "subdir": subdir_name,
            "name": file_path.name,
            "path": file_path,
            "count": count,
            "first": first_line,
            "last": last_line,
            "raw_text": raw_text
        }

        subdir_files_info.append(file_record)
        all_files_info.append(file_record)
        total_non_empty_lines += count

    if subdir_files_info:
        best_in_subdir = max(subdir_files_info, key=lambda item: item["count"])
        dir_best_files[subdir_name] = best_in_subdir

if not all_files_info:
    raise ValueError("Не найдено ни одного .txt файла для обработки")

overall_largest = max(all_files_info, key=lambda item: item["count"])


largest_file_out = RESULTS_DIR / "largest_file.txt"
largest_file_out.write_text(overall_largest["raw_text"], encoding="utf-8")


report_path = RESULTS_DIR / "files_report.txt"

with report_path.open("w", encoding="utf-8") as report:
    report.write("Обзор файлов данных\n")
    report.write("=" * 50 + "\n\n")

    for subdir_name in TARGET_SUBDIRS:
        report.write(f"Каталог: data/{subdir_name}\n")
        report.write("-" * 50 + "\n")

        for item in all_files_info:
            if item["subdir"] == subdir_name:
                report.write(f"Файл: {item['name']}\n")
                report.write(f"Непустых строк: {item['count']}\n")
                report.write(f"Первая непустая строка: {item['first']}\n")
                report.write(f"Последняя непустая строка: {item['last']}\n\n")

        if subdir_name in dir_best_files:
            best = dir_best_files[subdir_name]
            report.write(
                f"Лидер в каталоге data/{subdir_name}: {best['name']} "
                f"({best['count']} непустых строк)\n"
            )
        report.write("=" * 50 + "\n\n")

    report.write("Общие итоги по всем каталогам:\n")
    report.write(f"Всего непустых строк во всех файлах: {total_non_empty_lines}\n")
    report.write(
        f"Файл с наибольшим количеством строк во всём наборе: "
        f"data/{overall_largest['subdir']}/{overall_largest['name']} "
        f"({overall_largest['count']} строк)\n"
    )

print("Обзор файлов завершён")
print(f"Отчёт сохранён: {report_path}")
print(f"Копия самого большого файла сохранена: {largest_file_out}")
