def calculate_total(quantity_text: str, ticket_price: int) -> int:
    """Рассчитать стоимость билетов по количеству и цене."""
    quantity = int(quantity_text)
    return quantity * ticket_price


def show_total(quantity_text: str) -> None:
    """Вывести стоимость выбранных билетов."""
    total = calculate_total(quantity_text, ticket_price=350)
    print(f"К оплате: {total} руб.")


#show_total("два")
show_total("2")
#show_total("много")
show_total("3")
print("Готово")