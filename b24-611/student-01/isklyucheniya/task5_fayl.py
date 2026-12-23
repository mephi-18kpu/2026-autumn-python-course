from pathlib import Path

put_k_faylu = Path("message.txt")

try:
    with put_k_faylu.open("r", encoding="utf-8") as fayl:
        soobshchenie = fayl.read().strip()
        if not soobshchenie:
            raise ValueError("Файл не содержит сообщения")
        print(soobshchenie)
except ValueError as oshibka:
    print(oshibka)

print(fayl.closed)
