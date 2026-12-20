def calculate_total(quantity_text: str, ticket_price: int) -> int:
    quantity = int(quantity_text)
    return quantity * ticket_price


def show_total(quantity_text: str) -> None:
    total = calculate_total(quantity_text, 350)
    print(f"К оплате: {total} руб.")


# До ошибки выведется только «К оплате: 700 руб.»
# В <module> указан show_total("много"). Ошибка возникнет в int(quantity_text).
show_total("2")
show_total("много")
# До этого вызова и до «Готово» программа уже не дойдёт.
show_total("3")
print("Готово")
