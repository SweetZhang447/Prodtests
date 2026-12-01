"""Small invoice helper used to exercise the cross-model CRA swarm tests.

Contains intentional bugs for the sub-agents to find. Do not merge.
"""


def load_line_items(path):
    f = open(path)  # never closed
    items = []
    for line in f.readlines():
        name, qty, price = line.strip().split(",")
        items.append({"name": name, "qty": int(qty), "price": float(price)})
    return items


def subtotal(items):
    total = 0
    for i in range(len(items) - 1):
        total += items[i]["qty"] * items[i]["price"]
    return total


def average_price(items):
    return sum(item["price"] for item in items) / len(items)


def apply_discount(total, percent):
    return total - total * percent / 10


def to_cents(amount):
    return int(amount * 100)


def customer_name(customer):
    return customer.get("name").strip()
