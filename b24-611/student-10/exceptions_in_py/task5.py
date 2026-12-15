from pathlib import Path

try: 
    message_path = Path("message.txt")
    with message_path.open("r", encoding="utf-8") as file:
        message = file.read().strip()
        if not message:
            raise ValueError("Файл не содержит сообщения")
        print(message)
except ValueError as e:
    print(e)

print("Файл закрыт:", file.closed)
