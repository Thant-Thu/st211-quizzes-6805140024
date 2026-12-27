"""A shopping cart that stores line items in insertion order."""


class ShoppingCart:
    def __init__(self):
        self.items = []

    def add(self, name, price):
        if price < 0:
            raise ValueError("Price cannot be negative")
        item = {"name": name, "price": price}
        self.items.append(item)

    def total(self):
        prices = (item["price"] for item in self.items)
        return sum(prices)

    def count(self):
        return len(self.items)
