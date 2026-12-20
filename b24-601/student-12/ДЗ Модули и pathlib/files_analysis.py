from pathlib import Path

base = Path(__file__).resolve().parent
results = base / "results"
results.mkdir(exist_ok=True)

report = []
total = 0
all_counts = {}

for folder in ("series", "angles"):
    report.append(f"Каталог {folder}")
    # Для каждой папки начинаю подсчёт заново.
    counts = {}
    for path in sorted((base / "data" / folder).iterdir()):
        if not path.is_file() or path.suffix != ".txt":
            continue

        lines = []
        for line in path.read_text(encoding="utf-8").splitlines():
            # Строку из одних пробелов тоже считаю пустой.
            if line.strip():
                lines.append(line)

        counts[path] = len(lines)
        total += len(lines)
        report.append(f"{path.name} — непустых строк: {len(lines)}")
        if lines:
            report.append(f"Первая: {lines[0]}, последняя: {lines[-1]}")

    if counts:
        largest = max(counts, key=counts.get)
        report.append(f"Больше всего строк в {largest.name} ({counts[largest]})")
        all_counts.update(counts)
    report.append("")

report.append(f"Всего непустых строк: {total}")
if all_counts:
    # Здесь уже сравниваю файлы из обеих папок.
    largest = max(all_counts, key=all_counts.get)
    report.append(f"Самый большой файл: {largest.parent.name}/{largest.name}")
    # Копируем файл целиком, включая пустые строки.
    (results / "largest_file.txt").write_bytes(largest.read_bytes())

(results / "files_report.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
