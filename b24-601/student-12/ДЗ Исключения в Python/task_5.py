from pathlib import Path

# Ищем файл рядом с программой.
message_path = Path(__file__).with_name("message.txt")

try:
    with message_path.open(encoding="utf-8") as file:
        message = file.read().strip()
        if not message:
            raise ValueError("Файл не содержит сообщения")
        print(message)
except ValueError as error:
    print(error)

# Даже если файл пустой, после выхода из with здесь будет True.
print(file.closed)
