from pathlib import Path


def show_message(path):
    try:
        with open(path, encoding="utf-8") as file:
            text = file.read()
            if not text.strip():
                raise ValueError("Файл не содержит сообщения")
            print(text.strip())
    except ValueError as error:
        print(error)
    print(file.closed)


if __name__ == "__main__":
    show_message(Path(__file__).parent / "message.txt")
