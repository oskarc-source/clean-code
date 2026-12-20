"""The receipt of Pizzeria Pomodoro.

It works, and it has tests. It was also written in a hurry, the night before the opening.
"""

DELIVERY_FEE = 49
FREE_DELIVERY_FROM = 300
STUDENT_DISCOUNT = 0.1
EXPENSIVE_EXTRA_PRICE = 25
STANDARD_EXTRA_PRICE = 10
SMALL_PIZZA_MULTIPLIER = 0.8
FAMILY_PIZZA_MULTIPLIER = 2
VAT_RATE = 0.12
TEXT_WIDTH = 28
PRICE_WIDTH = 8
RECEIPT_WIDTH = TEXT_WIDTH + PRICE_WIDTH

MENU = {
    "margherita": 85,
    "vesuvio": 95,
    "funghi": 95,
    "capricciosa": 105,
    "quattro stagioni": 115,
}


def receipt(order, student, delivery):
    """Return the receipt for an order, as text."""
    lines = []
    subtotal = 0

    for pizza, size, extras in order:
        pizza_original_price = calculate_pizza_price(pizza, size)
        extras_total = 0

        for extra in extras:
            if extra == "prosciutto" or extra == "bufala":
                extras_total += EXPENSIVE_EXTRA_PRICE
            else:
                extras_total += STANDARD_EXTRA_PRICE

        if size == "family":
            extras_total = extras_total * FAMILY_PIZZA_MULTIPLIER
        lines.append(line(size.capitalize() + " " + pizza, pizza_original_price + extras_total))

        if len(extras) > 0:
            lines.append("  + " + ", ".join(extras))
        subtotal += pizza_original_price + extras_total

    total = subtotal

    lines.append("-" * RECEIPT_WIDTH)
    lines.append(line("Subtotal", subtotal))

    # 10 % off for students
    if student and total > 0:
        discount = total * STUDENT_DISCOUNT
        lines.append(line("Student discount", -discount))
        total = total - discount

    if delivery:
        if total >= FREE_DELIVERY_FROM:
            lines.append(line("Delivery", 0))
        else:
            lines.append(line("Delivery", DELIVERY_FEE))
            total = total + DELIVERY_FEE

    lines.append("=" * RECEIPT_WIDTH)
    lines.append(line("Total", total))
    lines.append(line("of which VAT", total - total / (1 + VAT_RATE)))
    return "\n".join(lines)


def calculate_pizza_price(pizza, size):
    """Return the price of a pizza."""

    if pizza not in MENU:
        raise ValueError("No such pizza: " + pizza)

    pizza_price = MENU[pizza]

    if pizza == "margherita":
        pizza_price = 85
    elif pizza == "vesuvio" or pizza == "funghi":
        pizza_price = 95
    elif pizza == "capricciosa":
        pizza_price = 105
    elif pizza == "quattro stagioni":
        pizza_price = 115
    else:
        raise ValueError("No such pizza: " + pizza)
    if size == "small":
        pizza_price = pizza_price * SMALL_PIZZA_MULTIPLIER
    elif size == "family":
        pizza_price = pizza_price * FAMILY_PIZZA_MULTIPLIER
    return pizza_price


def line(text, amount):
    """Return a formatted receipt line."""
    return text.ljust(TEXT_WIDTH) + f"{amount:{PRICE_WIDTH}.2f}"
