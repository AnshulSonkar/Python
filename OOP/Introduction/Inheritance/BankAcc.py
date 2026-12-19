# Practical Project: Bank Account System
# class BankAccount:

#     def __init__(self, holder, balance):

#         self.holder = holder
#         self.__balance = balance

#     # Getter
#     @property
#     def balance(self):
#         return self.__balance

#     # Deposit
#     def deposit(self, amount):

#         if amount > 0:
#             self.__balance += amount
#             print("Deposit Successful!")
#         else:
#             print("Invalid Deposit!")

#     # Withdraw
#     def withdraw(self, amount):

#         if amount <= 0:
#             print("Invalid Amount!")

#         elif amount > self.__balance:
#             print("Insufficient Balance!")

#         else:
#             self.__balance -= amount
#             print("Withdrawal Successful!")

#     # Display
#     def display(self):

#         print("\nAccount Holder:", self.holder)
#         print("Balance:", self.__balance)


# account = BankAccount("Rohit", 10000)

# account.display()

# account.deposit(5000)

# account.withdraw(3000)

# account.display()

# print("\nFinal Balance:", account.balance)
# 