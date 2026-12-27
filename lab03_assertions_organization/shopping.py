"""A shopping cart used to practise organizing tests in classes."""


class ShoppingCart:
    def __init__(self):
        self.items = []

    def add(self, name, price):
        if price < 0:
            raise ValueError("Price cannot be negative")
        self.items.append({"name": name, "price": price})

    def total(self):
        return sum(item["price"] for item in self.items)

    def count(self):
        return len(self.items)
