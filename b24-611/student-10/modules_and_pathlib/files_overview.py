
"""Обзор текстовых файлов в каталогах data/series и data/angles."""

# System imports
from pathlib import Path

# External imports

# User imports

#############################################

lesson_directory = Path(__file__).resolve().parent
data_directory = lesson_directory / "data"
results_directory = lesson_directory / "results"
results_directory.mkdir(exist_ok=True)

subfolders = ["series", "angles"]
report_lines = []

total_non_empty = 0
overall_max_count = -1
overall_max_name = ""
overall_max_text = ""

for folder_name in subfolders:
    current_dir = data_directory / folder_name

    txt_files = []
    for item in current_dir.iterdir():
        if item.is_file() and item.suffix == ".txt":
            txt_files.append(item)

    txt_files = sorted(txt_files)

    report_lines.append(f"Каталог: data/{folder_name}")

    dir_max_count = -1
    dir_max_name = ""

    for file_path in txt_files:
        text = file_path.read_text(encoding="utf-8")

        non_empty_lines = []
        for line in text.splitlines():
            stripped = line.strip()
            if stripped != "":
                non_empty_lines.append(stripped)

        count = len(non_empty_lines)
        total_non_empty = total_non_empty + count

        if count > 0:
            first_line = non_empty_lines[0]
            last_line = non_empty_lines[-1]
        else:
            first_line = "-"
            last_line = "-"

        report_lines.append(
            f"  {file_path.name}: непустых строк = {count}, "
            f"первая = '{first_line}', последняя = '{last_line}'"
        )

        if count > dir_max_count:
            dir_max_count = count
            dir_max_name = file_path.name

        if count > overall_max_count:
            overall_max_count = count
            overall_max_name = f"{folder_name}/{file_path.name}"
            overall_max_text = text

    report_lines.append(
        f"Наибольший файл в {folder_name}: {dir_max_name} ({dir_max_count} строк)"
    )
    report_lines.append("")

report_lines.append(f"Всего непустых строк во всех файлах: {total_non_empty}")
report_lines.append(
    f"Файл с наибольшим числом строк во всём наборе: {overall_max_name} ({overall_max_count} строк)"
)

report_path = results_directory / "files_report.txt"
report_path.write_text("\n".join(report_lines), encoding="utf-8")

largest_path = results_directory / "largest_file.txt"
largest_path.write_text(overall_max_text, encoding="utf-8")
