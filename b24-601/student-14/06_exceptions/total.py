def calculate_total(quantity_text: str, ticket_price: int) -> int:
    quantity = int(quantity_text)
    return quantity * ticket_price


def show_total(quantity_text: str) -> None:
    total = calculate_total(quantity_text, ticket_price=350)
    print(f"К оплате: {total} руб.")


# Прогноз: до traceback появится только «К оплате: 700 руб.».
# Во втором вызове int("много") вызовет ValueError и остановит программу.
show_total("2")
show_total("много")
show_total("3")
print("Готово")
