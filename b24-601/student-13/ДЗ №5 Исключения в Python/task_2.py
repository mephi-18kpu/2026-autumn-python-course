def calculate_total(quantity_text, ticket_price=350):
    return int(quantity_text) * ticket_price


def show_total(quantity_text):
    cost = calculate_total(quantity_text)
    print("К оплате:", cost, "руб.")


show_total("2")
show_total("много")
show_total("3")
print("Готово")
