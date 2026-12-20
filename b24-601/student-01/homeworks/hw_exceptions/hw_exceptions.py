
import traceback
from pathlib import Path


def calculate_total(quantity_text: str, ticket_price: int) -> int:
    quantity = int(quantity_text)
    return quantity * ticket_price


def show_total(quantity_text: str) -> None:
    total = calculate_total(quantity_text, ticket_price=350)
    print(f"К оплате: {total} руб.")


def task_1() -> None:
    for text in ("2", "0", "2.5"):
        print(f"int({text!r}):")
        print("Читаем количество билетов")
        try:
            quantity = int(text)
            print(f"Билетов выбрано: {quantity}")
        except ValueError as e:
            print(f"ValueError: {e}")


def task_2() -> None:
    try:
        show_total("2")
        show_total("много")
        show_total("3")
        print("Готово")
    except ValueError:
        traceback.print_exc()


def task_3() -> None:
    dividend = 360
    for divisor_text in ("3", "0", "три"):
        print(f"Ввод: {divisor_text}")
        try:
            divisor = int(divisor_text)
            quotient = dividend / divisor
        except ValueError as error:
            print(f"Введите целое число ({error})")
        except ZeroDivisionError:
            print("На ноль делить нельзя")
        else:
            print(f"Частное: {quotient}")
        finally:
            print("Попытка деления завершена")
        print("Следующая команда")


def parse_seat_number(text: str) -> int:
    try:
        seat = int(text)
    except ValueError as error:
        raise ValueError(f"Номер места должен быть целым числом, получено {text!r}") from error

    if not 1 <= seat <= 30:
        raise ValueError(f"Номер места должен быть от 1 до 30, получено {seat}")

    return seat


def task_4() -> None:
    for text in ("1", "30", "31", "пятое"):
        try:
            print(f"{text!r} -> {parse_seat_number(text)}")
        except ValueError as e:
            print(f"{text!r} -> ValueError: {e}")
            if e.__cause__ is not None:
                print(f"  причина: {e.__cause__!r}")


def show_message(path: Path) -> None:
    try:
        with path.open("r", encoding="utf-8") as file:
            message = file.read().strip()
            if not message:
                raise ValueError("Файл не содержит сообщения")
            print(message)
    except ValueError as e:
        print(e)
    print(file.closed)


def task_5() -> None:
    base_dir = Path(__file__).resolve().parent
    full_path = base_dir / "message.txt"
    empty_path = base_dir / "empty_message.txt"
    full_path.write_text("Добро пожаловать!", encoding="utf-8")
    empty_path.write_text("", encoding="utf-8")

    show_message(full_path)
    show_message(empty_path)


def main() -> None:
    for number, task in enumerate((task_1, task_2, task_3, task_4, task_5), start=1):
        print(f"\n===== Задание {number} =====")
        task()


if __name__ == "__main__":
    main()
