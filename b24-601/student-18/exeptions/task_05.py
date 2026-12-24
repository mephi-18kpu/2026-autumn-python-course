"""Проверка автоматического закрытия файла."""

# System imports
from pathlib import Path

# External imports

# User imports

#############################################


message_path = Path(__file__).resolve().parent / "message.txt"

try:
    with message_path.open("r", encoding="utf-8") as file:
        message = file.read().strip()

        if not message:
            raise ValueError("Файл не содержит сообщения")

        print(message)
except ValueError as error:
    print(error)

print(file.closed)
