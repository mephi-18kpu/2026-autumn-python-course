try:
    with open("test.txt", "r") as file:
        content = file.read()
        if content:
            print(content)
        else:
            print("Файл не содержит сообщения")
except ValueError as e:
    print(f"Ошибка: {e}")

print(file.closed)  # True