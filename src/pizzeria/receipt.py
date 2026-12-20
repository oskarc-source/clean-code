"""The receipt of Pizzeria Pomodoro.

It works, and it has tests. It was also written in a hurry, the night before the opening.
"""


def receipt(order, student, delivery):
    """Return the receipt for an order, as text."""
    lines = []
    subtotal = 0
    # order is a list of (pizza, size, extras)
    for order_line in order:
        pizza_original_price = price(order_line[0], order_line[1])
        extras_total = 0
        for extras in order_line[2]:
            if extras == "prosciutto" or extras == "bufala":
                extras_total += 25
            else:
                extras_total += 10
        if order_line[1] == "family":
            extras_total = extras_total * 2
        lines.append(
            (order_line[1].capitalize() + " " + order_line[0]).ljust(28)
            + f"{pizza_original_price + extras_total:8.2f}"
        )
        if len(order_line[2]) > 0:
            lines.append("  + " + ", ".join(order_line[2]))
        subtotal += pizza_original_price + extras_total

    total = subtotal

    lines.append("-" * 36)
    lines.append("Subtotal".ljust(28) + f"{subtotal:8.2f}")
    # 10 % off for students and seniors
    if student and total > 0:
        discount = total * 0.1
        lines.append("Student discount".ljust(28) + f"{-discount:8.2f}")
        total = total - discount
    if delivery:
        if total >= 300:
            lines.append("Delivery".ljust(28) + f"{0:8.2f}")
        else:
            lines.append("Delivery".ljust(28) + f"{49:8.2f}")
            total = total + 49
    lines.append("=" * 36)
    lines.append("Total".ljust(28) + f"{total:8.2f}")
    lines.append("of which VAT".ljust(28) + f"{total - total / 1.12:8.2f}")
    return "\n".join(lines)


def price(n, s):
    """Return the price of a pizza."""
    if n == "margherita":
        x = 85
    elif n == "vesuvio" or n == "funghi":
        x = 95
    elif n == "capricciosa":
        x = 105
    elif n == "quattro stagioni":
        x = 115
    else:
        raise ValueError("No such pizza: " + n)
    if s == "small":
        x = x * 0.8
    elif s == "family":
        x = x * 2
    # x = x * 1.25 for the big one, if we get bigger boxes
    return x
