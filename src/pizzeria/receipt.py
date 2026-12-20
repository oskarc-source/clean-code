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
        lines.append(
            (size.capitalize() + " " + pizza).ljust(TEXT_WIDTH)
            + f"{pizza_original_price + extras_total:{PRICE_WIDTH}.2f}"
        )

        if len(extras) > 0:
            lines.append("  + " + ", ".join(extras))
        subtotal += pizza_original_price + extras_total

    total = subtotal

    lines.append("-" * RECEIPT_WIDTH)
    lines.append("Subtotal".ljust(TEXT_WIDTH) + f"{subtotal:{PRICE_WIDTH}.2f}")

    # 10 % off for students
    if student and total > 0:
        discount = total * STUDENT_DISCOUNT
        lines.append("Student discount".ljust(TEXT_WIDTH) + f"{-discount:{PRICE_WIDTH}.2f}")
        total = total - discount

    if delivery:
        if total >= FREE_DELIVERY_FROM:
            lines.append("Delivery".ljust(TEXT_WIDTH) + f"{0:{PRICE_WIDTH}.2f}")
        else:
            lines.append("Delivery".ljust(TEXT_WIDTH) + f"{DELIVERY_FEE:{PRICE_WIDTH}.2f}")
            total = total + DELIVERY_FEE

    lines.append("=" * RECEIPT_WIDTH)
    lines.append("Total".ljust(TEXT_WIDTH) + f"{total:{PRICE_WIDTH}.2f}")
    lines.append(
        "of which VAT".ljust(TEXT_WIDTH) + f"{total - total / (1 + VAT_RATE):{PRICE_WIDTH}.2f}"
    )
    return "\n".join(lines)


def calculate_pizza_price(pizza, size):
    """Return the price of a pizza."""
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
