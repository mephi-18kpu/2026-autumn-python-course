from pathlib import Path
import traceback


def show_total(text):
    tickets = int(text)
    print("Билетов выбрано:", tickets)


def divide(text, handle_zero=True):
    try:
        divisor = int(text)
        result = 360 / divisor
    except ValueError:
        print('Нужно ввести целое число')
    except ZeroDivisionError:
        if not handle_zero:
            raise
        print('На ноль делить нельзя')
    else:
        print(f'Частное: {result}')
    finally:
        print('Попытка деления завершена')
    print('Следующая команда')


def parse_seat_number(text):
    try:
        number = int(text)
    except ValueError as error:
        raise ValueError('Номер места должен быть целым числом') from error
    if not 1 <= number <= 30:
        raise ValueError('Номер места должен быть от 1 до 30')
    return number


def read_message(path):
    try:
        with path.open(encoding='utf-8') as file:
            message = file.read().strip()
            if not message:
                raise ValueError('Файл не содержит сообщения')
            print(message)
    except ValueError as error:
        print(error)
    print(file.closed)


def main():
    print('Задание 1')
    for text in ('2','0','2.5'):
        try:
            show_total(text)
        except ValueError as error:
            print(type(error).__name__, error)
    print('Задание 2')
    try:
        show_total('2')
        show_total('много')
        show_total('3')
        print('Готово')
    except ValueError:
        traceback.print_exc()
    print('Задание 3')
    for text in ('3','0','три'):
        divide(text)
    try:
        divide('0', False)
    except ZeroDivisionError:
        print('ZeroDivisionError')
    print('Задание 4')
    examples = ['1', '30', '31', 'пятое']
    for text in examples:
        try:
            print(parse_seat_number(text))
        except ValueError as error:
            print(error)
            if error.__cause__:
                print('Причина:', error.__cause__)
    print('Задание 5')
    root = Path(__file__).resolve().parent
    read_message(root/'message.txt')
    read_message(root/'empty.txt')

if __name__ == '__main__':
    main()
