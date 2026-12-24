def calculate_total(quantity_text: str, ticket_price: int) -> int:
    quantity = int(quantity_text)
    return quantity * ticket_price


def show_total(quantity_text: str) -> None:
    total = calculate_total(quantity_text, ticket_price=350)
    print(f"К оплате: {total} руб.")


# До ошибки появится только "К оплате: 700 руб.".
# В <module> указан второй вызов show_total("много").
# Ошибка ValueError возникает в int(quantity_text). Дальше программа не идёт.
if __name__ == "__main__":
    show_total("2")
    show_total("много")
    show_total("3")
    print("Готово")
