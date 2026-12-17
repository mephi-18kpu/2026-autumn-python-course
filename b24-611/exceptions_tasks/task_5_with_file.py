"""Задание 5. Закрытие файла через with."""

# System imports
from pathlib import Path
from tempfile import TemporaryDirectory

# External imports

# User imports

#############################################


def show_message(message_path: Path) -> None:
    """Вывести сообщение из файла и состояние файла после обработки."""
    try:
        with message_path.open("r", encoding="utf-8") as file:
            message = file.read().strip()
            if not message:
                raise ValueError("Файл не содержит сообщения")
            print(message)
    except ValueError as error:
        print(error)

    # Имя file остаётся доступным после with. Файл закрыт при любом исходе:
    # выход из with происходит до перехода в обработчик except.
    print(file.closed)


# Файлы создаются во временной папке, чтобы не оставлять message.txt в проекте.
with TemporaryDirectory() as directory:
    message_path = Path(directory) / "message.txt"

    message_path.write_text("Добро пожаловать!", encoding="utf-8")
    show_message(message_path)  # Добро пожаловать! / True

    message_path.write_text("", encoding="utf-8")
    show_message(message_path)  # Файл не содержит сообщения / True
