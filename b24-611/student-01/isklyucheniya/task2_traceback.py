def calculate_total(quantity_text: str, ticket_price: int) -> int:
    """Рассчитать стоимость билетов по количеству и цене."""
    kolichestvo = int(quantity_text)
    return kolichestvo * ticket_price


def show_total(quantity_text: str) -> None:
    """Вывести стоимость выбранных билетов."""
    itogo = calculate_total(quantity_text, ticket_price=350)
    print(f"К оплате: {itogo} руб.")


spisok_zayavok = ("2", "много", "3")
for zayavka in spisok_zayavok:
    show_total(zayavka)

print("Готово")
