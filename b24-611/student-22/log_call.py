"""Декоратор log_call: вывод имени функции и аргументов перед вызовом."""


def log_call(function):
    """Выводит имя функции и аргументы, затем вызывает её один раз.

    Args:
        function: Исходная функция.

    Returns:
        Обёртка, которая принимает любые аргументы и возвращает результат
        исходной функции.
    """

    def wrapper(*args, **kwargs):
        # args - кортеж позиционных аргументов, kwargs - словарь именованных.
        print(f"{function.__name__}: args={args}, kwargs={kwargs}")
        # Запись выполняется до вызова: если функция завершится исключением,
        # вызов всё равно будет записан, а исключение пройдёт наружу.
        return function(*args, **kwargs)

    return wrapper


@log_call
def add(a, b):
    return a + b


print(add(2, b=3))
