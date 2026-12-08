# First Class
# class Car:
#     brand = "Toyota"
#     color = "Red"
#     speed = 120


# car1 = Car()

# print(car1.brand)
# print(car1.color)
# print(car1.speed)
# 


#Creating Methods Inside a Class 
# class Car:

#     def start(self):
#         print("Car is starting...")

#     def stop(self):
#         print("Car is stopping...")


# car1 = Car()

# car1.start()
# car1.stop()


# Understanding self
# class Student:

#     def display(self):
#         print("Student information")


# student1 = Student()

# student1.display()
# 


# Multiple Objects from One Class
# class Student:

#     def display(self):
#         print("Student:", self.name)
#         print("Age:", self.age)


# student1 = Student()
# student1.name = "Anshul"
# student1.age = 20

# student2 = Student()
# student2.name = "Rahul"
# student2.age = 21

# student1.display()

# print()

# student2.display()
# 


# Practical Example: Bank Account
# class BankAccount:

#     def display(self):
#         print("Account Holder:", self.name)
#         print("Balance:", self.balance)

#     def deposit(self, amount):
#         self.balance += amount
#         print("Deposited:", amount)

#     def withdraw(self, amount):
#         if amount <= self.balance:
#             self.balance -= amount
#             print("Withdrawn:", amount)
#         else:
#             print("Insufficient Balance")


# account1 = BankAccount()

# account1.name = "Anshul"
# account1.balance = 5000

# account1.deposit(2000)
# account1.withdraw(1000)

# account1.display() 
# 


# CONSTRUCTOR
# A constructor is a special method that initializes an object when it is created.

# In Python, we use:
# def __init__(self):

# The __init__() method is automatically called when you create an object.
# class Student:

#     def __init__(self):
#         print("Constructor called!")

# student1 = Student()
# student2 = Student()
# 


# Parameterized Constructor
# class Student:
#  def __init__(self, name, age):
#         self.name = name
#         self.age = age

#  def display(self):
#         print("Name:", self.name)
#         print("Age:", self.age)


# student1 = Student("Anshul", 20)
# student2 = Student("Rahul", 21)

# student1.display()

# print()

# student2.display() 
# 


# Default Constructor
# A constructor that doesn't require additional arguments (other than self) is commonly called a default or no-argument constructor.
# class Car:

#     def __init__(self):
#         self.brand = "Toyota"
#         self.color = "Black"

#     def display(self):
#         print("Brand:", self.brand)
#         print("Color:", self.color)


# car1 = Car()

# car1.display()
# 


# Constructor with Default Parameters
# class Employee:

#     def __init__(self, name="Unknown", salary=10000):
#         self.name = name
#         self.salary = salary

#     def display(self):
#         print("Name:", self.name)
#         print("Salary:", self.salary)


# emp1 = Employee("Rohit", 50000)
# emp2 = Employee("Rahul")
# emp3 = Employee()

# emp1.display()
# print()

# emp2.display()
# print()

# emp3.display()
# 


# Python does not support multiple independent __init__() methods in the same class.
# class Student:

#     def __init__(self):
#         print("First constructor")

#     def __init__(self, name):
#         print("Second constructor:", name)


# student1 = Student("Rohit")
# 


# Default parameters:
# class Student:

#     def __init__(self, name="Unknown", age=0):
#         self.name = name
#         self.age = age

#     def display(self):
#         print(self.name, self.age)


# student1 = Student()
# student2 = Student("Rohit")
# student3 = Student("Rahul", 21)

# student1.display()
# student2.display()
# student3.display()
# 


# Real-World Example: Bank Account
# class BankAccount:

#     def __init__(self, account_holder, balance):
#         self.account_holder = account_holder
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance += amount
#         print("Deposited:", amount)

#     def withdraw(self, amount):
#         if amount <= self.balance:
#             self.balance -= amount
#             print("Withdrawn:", amount)
#         else:
#             print("Insufficient balance!")

#     def display(self):
#         print("Account Holder:", self.account_holder)
#         print("Balance:", self.balance)


# account1 = BankAccount("Rohit", 5000)

# account1.deposit(2000)
# account1.withdraw(1000)

# account1.display()
# 


# Instance Variables
# Every object can have its own separate values.
# class Student:

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age


# student1 = Student("Rohit", 20)
# student2 = Student("Rahul", 21)

# print(student1.name)
# print(student1.age)

# print(student2.name)
# print(student2.age)
# 


# Class Variables
# class Student:

#     college = "RGPV"

#     def __init__(self, name):
#         self.name = name


# student1 = Student("Rohit")
# student2 = Student("Rahul")

# print(student1.name)
# print(student1.college)

# print(student2.name)
# print(student2.college) 
# 


# Understanding Shared Data
# class Student:

#     college = "RGPV"

#     def __init__(self, name):
#         self.name = name


# student1 = Student("Rohit")
# student2 = Student("Rahul")

# Student.college = "IIT"

# print(student1.college)
# print(student2.college)
# 


# Instance Variable Can Override Class Variable
# class Student:

#     college = "RGPV"

#     def __init__(self, name):
#         self.name = name


# student1 = Student("Rohit")
# student2 = Student("Rahul")

# student1.college = "IIT"

# print(student1.college)
# print(student2.college)
# print(Student.college)
# 


# Practical Example: Employee Management
# class Employee:

#     company = "Google"
#     total_employees = 0

#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#         Employee.total_employees += 1

#     def display(self):
#         print("Name:", self.name)
#         print("Salary:", self.salary)
#         print("Company:", Employee.company)


# emp1 = Employee("Rohit", 50000)
# emp2 = Employee("Rahul", 60000)
# emp3 = Employee("Priya", 70000)

# emp1.display()

# print()

# emp2.display()

# print()

# print("Total Employees:", Employee.total_employees)
# 


# Mutable Class Variable – Important Warning!
# class Student:

#     subjects = []

# student1 = Student()
# student2 = Student()

# student1.subjects.append("Python")

# print(student1.subjects)
# print(student2.subjects)
# 


# Practise Ques
# Student class in Python
# class Student:
#     # Class variable (shared by all instances)
#     college = "National Institute of Technology"

#     def __init__(self, name, roll_number):
#         # Instance variables (unique to each instance)
#         self.name = name
#         self.roll_number = roll_number

#     def display(self):
#         print(f"Name: {self.name}, Roll No: {self.roll_number}, College: {Student.college}")


# # Example usage
# student1 = Student("Aarav", 101)
# student2 = Student("Priya", 102)

# student1.display()
# student2.display()
# 


# Employee class in Python
# class Employee:
#     # Class variable (shared across all employees)
#     company_name = "TechCorp India"

#     def __init__(self, name, salary):
#         # Instance variables (unique to each employee)
#         self.name = name
#         self.salary = salary

#     def display(self):
#         print(f"Employee: {self.name}, Salary: ₹{self.salary:,}, Company: {Employee.company_name}")


# # Example usage
# emp1 = Employee("Rohan", 75000)
# emp2 = Employee("Ananya", 85000)

# emp1.display()
# emp2.display()
# 


# counter class in python
# class Counter:
#     # Class variable (tracks total instances across the class)
#     count = 0

#     def __init__(self):
#         # Increment the shared class variable every time a new object is created
#         Counter.count += 1

#     @classmethod
#     def get_count(cls):
#         return cls.count


# # Example usage
# c1 = Counter()
# c2 = Counter()
# c3 = Counter()

# print(f"Total objects created: {Counter.count}")
# 


# mutable class-level list
# class Team:
#     # Mutable class variable (shared list across all instances)
#     members = []

#     def __init__(self, team_name):
#         self.team_name = team_name

#     def add_member(self, member_name):
#         # Modifies the shared list in-place
#         self.members.append(member_name)


# # Create two separate Team objects
# team_alpha = Team("Alpha")
# team_beta = Team("Beta")

# # Modify the list using two different objects
# team_alpha.add_member("Aarav")
# team_beta.add_member("Priya")

# # Observe the result across both objects and the class
# print("Alpha members:", team_alpha.members)
# print("Beta members: ", team_beta.members)
# print("Class members:", Team.members)
# 


# Practise Ques
# Employee Class
# class Employee:
#     # Class variable (shared across all employees)
#     company_name = "TechCorp India"

#     def __init__(self, name, salary):
#         # Instance variables (unique to each employee)
#         self.name = name
#         self.salary = salary

#     def display(self):
#         print(f"Employee: {self.name}, Salary: ₹{self.salary:,}, Company: {Employee.company_name}")

# emp1 = Employee("Rohan", 75000)
# emp2 = Employee("Ananya", 85000)

# emp1.display()
# emp2.display()


# Instance Methods (self)
# An instance method is a method that works with the individual object's data (instance variables).

# Example
# class Student:

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def display(self):
#         print("Name:", self.name)
#         print("Age:", self.age)


# student1 = Student("Rohit", 21)
# student2 = Student("Rahul", 22)

# student1.display()
# print()

# student2.display()
# 


# Class Methods (cls)
# A class method works with the class itself rather than an individual object. 
# Example
# class Employee:

#     company = "Google"

#     @classmethod
#     def change_company(cls, new_company):
#         cls.company = new_company

#     @classmethod
#     def display_company(cls):
#         print("Company:", cls.company)


# Employee.display_company()

# Employee.change_company("Microsoft")

# Employee.display_company()
# 


# Static Methods (@staticmethod)
# class Calculator:

#     @staticmethod
#     def add(a, b):
#         return a + b

#     @staticmethod
#     def multiply(a, b):
#         return a * b


# print(Calculator.add(10, 20))
# print(Calculator.multiply(5, 4))
# 


# Understanding Decorators
# @classmethod
# @classmethod
# def method_name(cls):
#     pass


# @staticmethod
# @staticmethod
# def method_name():
#     pass


# Practical Example 1: Employee Management
# Let's combine all three methods in one class.
# class Employee:

#     company = "Google"

#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     # Instance Method
#     def display(self):
#         print("Employee:", self.name)
#         print("Salary:", self.salary)
#         print("Company:", Employee.company)

#     # Class Method
#     @classmethod
#     def change_company(cls, company_name):
#         cls.company = company_name

#     # Static Method
#     @staticmethod
#     def is_valid_salary(salary):
#         return salary > 0


# emp1 = Employee("Rohit", 50000)

# emp1.display()

# print("\nChanging Company...")

# Employee.change_company("Microsoft")

# emp1.display()

# print("\nSalary Validation:")

# print(Employee.is_valid_salary(50000))
# print(Employee.is_valid_salary(-100))
# 


# Practical Example 2: Bank Account
# class BankAccount:

#     bank_name = "SBI"

#     def __init__(self, holder, balance):
#         self.holder = holder
#         self.balance = balance

#     # Instance Method
#     def deposit(self, amount):

#         if amount > 0:
#             self.balance += amount
#             print("Deposit Successful!")

#         else:
#             print("Invalid Amount!")

#     # Instance Method
#     def withdraw(self, amount):

#         if 0 < amount <= self.balance:
#             self.balance -= amount
#             print("Withdrawal Successful!")

#         else:
#             print("Insufficient Balance!")

#     # Class Method
#     @classmethod
#     def change_bank(cls, new_name):
#         cls.bank_name = new_name

#     # Static Method
#     @staticmethod
#     def validate_amount(amount):
#         return amount > 0

#     def display(self):
#         print("\nAccount Holder:", self.holder)
#         print("Bank:", self.bank_name)
#         print("Balance:", self.balance)


# account1 = BankAccount("Rohit", 10000)

# account1.display()

# account1.deposit(5000)

# account1.withdraw(2000)

# account1.display()

# print("\nValidation:", BankAccount.validate_amount(500))

# BankAccount.change_bank("HDFC")

# account1.display()
# 

