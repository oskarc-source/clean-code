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

PIZZA_SIZE_MULTIPLIER = {
    "small": SMALL_PIZZA_MULTIPLIER,
    "normal": 1,
    "family": FAMILY_PIZZA_MULTIPLIER,
}


def receipt(order, student, delivery):
    """Return the receipt for an order, as text."""
    lines = []
    subtotal = 0

    for pizza, size, extras in order:
        pizza_original_price = calculate_pizza_price(pizza, size)
        extras_total = calculate_pizza_extras(extras, size)

        pizza_total = pizza_original_price + extras_total
        lines.extend(format_pizza_lines(pizza, size, extras, pizza_total))

        subtotal += pizza_total

    total = subtotal

    lines.append("-" * RECEIPT_WIDTH)
    lines.append(line("Subtotal", subtotal))

    # 10 % off for students
    if student and total > 0:
        discount = total * STUDENT_DISCOUNT
        lines.append(line("Student discount", -discount))
        total = total - discount

    if delivery:
        delivery_fee = calculate_delivery_fee(total)
        lines.append(line("Delivery", delivery_fee))
        total = total + delivery_fee

    lines.append("=" * RECEIPT_WIDTH)
    lines.append(line("Total", total))
    lines.append(line("of which VAT", calculate_vat(total)))
    return "\n".join(lines)


def calculate_pizza_price(pizza, size):
    """Return the price of a pizza."""

    if pizza not in MENU:
        raise ValueError("No such pizza: " + pizza)

    pizza_price = MENU[pizza]
    pizza_price *= PIZZA_SIZE_MULTIPLIER.get(size, 1)
    return pizza_price


def calculate_pizza_extras(extras, size):
    """Return the total price for a pizza's extra toppings."""
    extras_total = 0

    for extra in extras:
        if extra == "prosciutto" or extra == "bufala":
            extras_total += EXPENSIVE_EXTRA_PRICE
        else:
            extras_total += STANDARD_EXTRA_PRICE

    if size == "family":
        extras_total = extras_total * FAMILY_PIZZA_MULTIPLIER

    return extras_total


def calculate_delivery_fee(total):
    """Return the delivery fee based on the order total."""
    if total >= FREE_DELIVERY_FROM:
        return 0
    else:
        return DELIVERY_FEE


def calculate_vat(total):
    """Return the VAT amount included in the total price."""
    return total - total / (1 + VAT_RATE)


def format_pizza_lines(pizza, size, extras, pizza_total):
    """Return formatted receipt lines for a pizza and its extras."""
    lines = []

    lines.append(line(size.capitalize() + " " + pizza, pizza_total))

    if len(extras) > 0:
        lines.append("  + " + ", ".join(extras))

    return lines


def line(text, amount):
    """Return a formatted receipt line."""
    return text.ljust(TEXT_WIDTH) + f"{amount:{PRICE_WIDTH}.2f}"
