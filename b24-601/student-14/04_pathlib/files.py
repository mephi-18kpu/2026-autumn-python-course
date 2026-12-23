from pathlib import Path

base = Path(__file__).resolve().parent
results = base / "results"
results.mkdir(exist_ok=True)
report = []
total = 0
sizes = {}

for name in ("series", "angles"):
    folder = base / "data" / name
    counts = {}
    report.append(name)
    for path in sorted(folder.iterdir()):
        if not path.is_file() or path.suffix != ".txt":
            continue
        lines = []
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                lines.append(line)
        counts[path] = len(lines)
        total += len(lines)
        report.append(f"{path.name}: строк {len(lines)}")
        if lines:
            report.append(f"Первая: {lines[0]}, последняя: {lines[-1]}")
    if counts:
        largest = max(counts, key=counts.get)
        report.append(f"Больше всего строк в {name}: {largest.name}\n")
    sizes.update(counts)

report.append(f"Всего непустых строк: {total}")
if sizes:
    largest = max(sizes, key=sizes.get)
    report.append(f"Самый длинный файл: {largest.name}")
    (results / "largest_file.txt").write_bytes(largest.read_bytes())
(results / "files_report.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
