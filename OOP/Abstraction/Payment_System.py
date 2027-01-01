# Practical Project: Payment System
from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class UPI(Payment):

    def pay(self, amount):
        print(f"Paid Rs.{amount} using UPI")


class CreditCard(Payment):

    def pay(self, amount):
        print(f"Paid Rs.{amount} using Credit Card")


class Cash(Payment):

    def pay(self, amount):
        print(f"Paid Rs.{amount} using Cash")


# Creating objects
upi = UPI()
card = CreditCard()
cash = Cash()

# Making payments (simulation only)
upi.pay(500)
card.pay(1200)
cash.pay(300)

