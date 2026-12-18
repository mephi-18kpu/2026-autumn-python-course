from pathlib import Path

# Получаем пути к папкам
directory = Path(__file__).resolve().parent

series = directory / "data" / "series"
angles = directory / "data" / "angles"

folders = [series, angles]

# Переменные для общих результатов
total_count = 0
max_count = -1
largest_file = None

report = ""

# Перебираем папки
for folder in folders:

    report += f"Каталог: {folder.name}\n\n"

    # Максимум внутри текущей папки
    folder_max_count = -1
    folder_largest_file = None

    # Перебираем файлы
    for path in sorted(folder.iterdir()):

        if path.is_file() and path.suffix == ".txt":

            # Читаем содержимое
            text = path.read_text(encoding="utf-8")
            lines = text.splitlines()

            # Отбираем непустые строки
            valid_lines = []

            for line in lines:
                if line.strip():
                    valid_lines.append(line)

            count = len(valid_lines)

            # Получаем первую и последнюю строки
            if count > 0:
                first = valid_lines[0]
                last = valid_lines[-1]
            else:
                first = "Нет данных"
                last = "Нет данных"

            # Считаем общее количество строк
            total_count += count

            # Ищем максимум внутри папки
            if count > folder_max_count:
                folder_max_count = count
                folder_largest_file = path

            # Ищем максимум среди всех файлов
            if count > max_count:
                max_count = count
                largest_file = path

            # Добавляем информацию в отчёт
            report += f"Файл: {path.name}\n"
            report += f"Количество строк: {count}\n"
            report += f"Первая строка: {first}\n"
            report += f"Последняя строка: {last}\n\n"

    # Результат по текущей папке
    if folder_largest_file is not None:
        report += (
            f"Самый большой файл каталога: "
            f"{folder_largest_file.name}\n"
        )
        report += f"Количество строк: {folder_max_count}\n\n"
    else:
        report += "Текстовых файлов нет\n\n"

# Добавляем общие результаты
report += "ОБЩИЕ РЕЗУЛЬТАТЫ\n"
report += f"Всего непустых строк: {total_count}\n"

# Создаём папку результатов
results = directory / "results"
results.mkdir(exist_ok=True)

# Копируем самый большой файл
if largest_file is not None:

    report += f"Самый большой файл: {largest_file.name}\n"
    report += f"Каталог: {largest_file.parent.name}\n"
    report += f"Количество строк: {max_count}\n"

    largest_text = largest_file.read_text(encoding="utf-8")

    copy_path = results / "largest_file.txt"
    copy_path.write_text(largest_text, encoding="utf-8")

else:
    report += "Текстовых файлов нет\n"

    # Обновляем результат, даже если входных файлов нет
    copy_path = results / "largest_file.txt"
    copy_path.write_text("", encoding="utf-8")

# Сохраняем отчёт
report_path = results / "files_report.txt"
report_path.write_text(report, encoding="utf-8")

print("Обработка завершена!")

