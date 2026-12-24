from pathlib import Path


base_dir = Path(__file__).resolve().parent
results = base_dir / "results"
results.mkdir(exist_ok=True)

total = 0
largest_count = -1
largest_file = None

with (results / "files_report.txt").open("w", encoding="utf-8") as report:
    for name in ["series", "angles"]:
        folder = base_dir / "data" / name
        print(f"Каталог {name}", file=report)
        max_count = -1
        for path in sorted(folder.iterdir()):
            if not path.is_file() or path.suffix != ".txt":
                continue

            lines = []
            for line in path.read_text(encoding="utf-8").splitlines():
                if line.strip():
                    lines.append(line.strip())

            count = len(lines)
            total += count
            first = lines[0] if lines else "-"
            last = lines[-1] if lines else "-"
            print(f"{path.name}: строк {count}, первая {first}, последняя {last}", file=report)

            if count > max_count:
                max_count = count
                longest = path.name
            if count > largest_count:
                largest_count = count
                largest_file = path

        if max_count >= 0:
            print(f"Больше всего строк в каталоге: {longest} ({max_count})\n", file=report)
        else:
            print("Нет текстовых файлов\n", file=report)

    print(f"Всего непустых строк: {total}", file=report)
    if largest_file is not None:
        print(f"Самый большой файл: {largest_file.parent.name}/{largest_file.name}", file=report)
        (results / "largest_file.txt").write_bytes(largest_file.read_bytes())
    else:
        (results / "largest_file.txt").write_text("", encoding="utf-8")
