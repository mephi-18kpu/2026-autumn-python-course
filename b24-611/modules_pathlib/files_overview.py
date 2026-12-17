"""Обзор файлов данных в каталогах series и angles."""

# System imports
from pathlib import Path

# External imports

# User imports

#############################################

INPUT_DIRECTORY_NAMES = ("series", "angles")


def find_data_directory(script_directory: Path) -> Path:
    """Найти каталог data.

    Сначала проверяется каталог data рядом со скриптом. Если его нет,
    поиск идёт вверх по родительским каталогам до code-examples/Модули и pathlib/data.

    Args:
        script_directory: Каталог, в котором лежит скрипт.

    Returns:
        Путь к каталогу data.

    Raises:
        FileNotFoundError: Каталог data не найден.
    """
    local_directory = script_directory / "data"
    if local_directory.is_dir():
        return local_directory

    for parent in script_directory.parents:
        course_directory = parent / "code-examples" / "Модули и pathlib" / "data"
        if course_directory.is_dir():
            return course_directory

    raise FileNotFoundError("Каталог data не найден рядом со скриптом и в code-examples")


def collect_text_files(directory: Path) -> list[Path]:
    """Вернуть обычные .txt-файлы каталога, отсортированные по имени.

    iterdir() не гарантирует порядок и не фильтрует элементы, поэтому
    файлы отбираются проверками и сортируются явно.
    """
    text_files = []

    for path in directory.iterdir():
        if path.is_file() and path.suffix.lower() == ".txt":
            text_files.append(path)

    return sorted(text_files, key=lambda path: path.name)


def read_non_empty_lines(path: Path) -> list[str]:
    """Прочитать файл в UTF-8 и вернуть непустые строки без пробелов по краям."""
    lines = []

    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped:  # Пустая строка и строка из пробелов не считаются.
            lines.append(stripped)

    return lines


def analyze_file(path: Path) -> dict:
    """Определить число непустых строк, первую и последнюю непустую строку."""
    lines = read_non_empty_lines(path)

    return {
        "path": path,
        "count": len(lines),
        "first": lines[0] if lines else None,
        "last": lines[-1] if lines else None,
    }


def find_largest(records: list[dict]) -> dict:
    """Найти запись с наибольшим числом строк.

    При равенстве выбирается первая запись в порядке списка, поэтому результат
    не зависит от порядка iterdir().
    """
    return max(records, key=lambda record: record["count"])


def build_report(records_by_directory: dict[str, list[dict]]) -> tuple[str, dict | None]:
    """Собрать текст отчёта и найти файл с наибольшим числом строк в наборе.

    Returns:
        Текст отчёта и запись о наибольшем файле (None, если файлов нет).
    """
    lines = ["Отчёт по файлам данных", ""]
    all_records = []

    for directory_name, records in records_by_directory.items():
        lines.append(f"Каталог {directory_name}")

        for record in records:
            name = record["path"].name
            if record["count"] == 0:
                lines.append(f"  {name}: непустых строк нет")
            else:
                lines.append(
                    f"  {name}: непустых строк {record['count']}, "
                    f"первая: {record['first']}, последняя: {record['last']}"
                )

        if records:
            largest = find_largest(records)
            lines.append(f"  Наибольшее число строк: {largest['path'].name} ({largest['count']})")
        else:
            lines.append("  Подходящих файлов нет")

        directory_total = sum(record["count"] for record in records)
        lines.append(f"  Всего непустых строк в каталоге: {directory_total}")
        lines.append("")

        for record in records:
            record["directory"] = directory_name
            all_records.append(record)

    lines.append("Общие результаты")
    lines.append(f"  Обработано файлов: {len(all_records)}")
    lines.append(f"  Всего непустых строк: {sum(record['count'] for record in all_records)}")

    overall_largest = None
    if all_records:
        overall_largest = find_largest(all_records)
        source_name = f"{overall_largest['directory']}/{overall_largest['path'].name}"
        lines.append(
            f"  Наибольшее число строк во всём наборе: {source_name} ({overall_largest['count']})"
        )
        lines.append(f"  Исходное имя файла: {overall_largest['path'].name}")
        lines.append("  Содержимое сохранено в results/largest_file.txt")

    return "\n".join(lines) + "\n", overall_largest


def main() -> None:
    """Проанализировать файлы данных и записать результаты в каталог results."""
    script_directory = Path(__file__).resolve().parent
    data_directory = find_data_directory(script_directory)
    results_directory = script_directory / "results"
    results_directory.mkdir(exist_ok=True)

    records_by_directory = {}
    for directory_name in INPUT_DIRECTORY_NAMES:
        paths = collect_text_files(data_directory / directory_name)
        records_by_directory[directory_name] = [analyze_file(path) for path in paths]

    report, overall_largest = build_report(records_by_directory)

    # write_text открывает файл в режиме "w": при повторном запуске он перезаписывается.
    (results_directory / "files_report.txt").write_text(report, encoding="utf-8")
    if overall_largest is not None:
        largest_text = overall_largest["path"].read_text(encoding="utf-8")
        (results_directory / "largest_file.txt").write_text(largest_text, encoding="utf-8")

    print(report, end="")


if __name__ == "__main__":
    main()
