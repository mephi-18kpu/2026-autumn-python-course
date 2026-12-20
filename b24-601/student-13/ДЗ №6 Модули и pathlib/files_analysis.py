from pathlib import Path
from shutil import copyfile


def read_lines(path):
    text = path.read_text(encoding="utf-8")
    return [line for line in text.splitlines() if line.strip()]


def main():
    root = Path(__file__).resolve().parent
    output = root / "results"
    output.mkdir(exist_ok=True)
    sizes = {}

    with (output / "files_report.txt").open("w", encoding="utf-8") as report:
        for directory in ("angles", "series"):
            folder = root / "data" / directory
            files = sorted(p for p in folder.iterdir() if p.is_file() and p.suffix == ".txt")
            print(directory, file=report)
            for path in files:
                lines = read_lines(path)
                sizes[path] = len(lines)
                print(f"{path.name} — строк: {len(lines)}", file=report)
                if lines:
                    print(f"Первая строка: {lines[0]}, последняя: {lines[-1]}", file=report)

            if files:
                leader = max(files, key=sizes.get)
                print(f"Больше всего строк в {leader.name} ({sizes[leader]})\n", file=report)

        print("Всего непустых строк:", sum(sizes.values()), file=report)
        if sizes:
            largest = max(sizes, key=sizes.get)
            print("Самый большой файл:", largest.relative_to(root / "data"), file=report)
            copyfile(largest, output / "largest_file.txt")


if __name__ == "__main__":
    main()
