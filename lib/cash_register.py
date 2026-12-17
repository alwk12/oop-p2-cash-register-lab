#!/usr/bin/env python3


class CashRegister:
    def __init__(self, discount=0):
        self._discount = 0
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    def get_discount(self):
        return self._discount

    def set_discount(self, discount):
        if type(discount) == int and discount >= 0 and discount <= 100:
            self._discount = discount
        else:
            print("Not valid discount")

    discount = property(get_discount, set_discount)

    def add_item(self, item, price, quantity=1):
        self.total += price * quantity
        for i in range(quantity):
            self.items.append(item)
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )

    def apply_discount(self):
        if self.discount == 0:
            print("There is no discount to apply.")
        else:
            self.total = self.total - (self.total * self.discount / 100)
            if self.total == int(self.total):
                self.total = int(self.total)
            print(f"After the discount, the total comes to ${self.total}.")

    def void_last_transaction(self):
        if len(self.previous_transactions) == 0:
            print("There are no transactions to void.")
        else:
            last = self.previous_transactions.pop()
            self.total -= last["price"] * last["quantity"]
            for i in range(last["quantity"]):
                self.items.pop()
