#!/usr/bin/env python3

class CashRegister:
    def __init__(self, discount=0):
        self._discount = 0  # default so an invalid value doesn't crash later reads
        self.discount = discount  # goes through the setter below
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        # Must be an integer from 0 to 100 inclusive
        if isinstance(value, int) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        # Add the cost of every unit to the total
        self.total += price * quantity
        # Add the item once per unit
        self.items.extend([item] * quantity)
        # Record the transaction so it can be voided later
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )

    def apply_discount(self):
        # Nothing to discount if there is no discount set or nothing was bought
        if not self.discount or not self.previous_transactions:
            print("There is no discount to apply.")
            return
        # Take the discount percentage off the total, keeping it a whole number
        self.total = int(self.total * (100 - self.discount) / 100)
        print(f"After the discount, the total comes to ${self.total}.")

    def void_last_transaction(self):
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return
        last = self.previous_transactions.pop()
        # Undo the cost and remove that transaction's items
        self.total -= last["price"] * last["quantity"]
        if last["quantity"] > 0:
            del self.items[-last["quantity"]:]