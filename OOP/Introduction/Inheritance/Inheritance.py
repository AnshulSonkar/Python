# Basic Syntax
# class Parent:

#     def display(self):
#         print("This is Parent class")


# class Child(Parent):

#     def show(self):
#         print("This is Child class")


# obj = Child()

# obj.display()
# obj.show()


# Sinle Inheritance
# class Animal:

#     def eat(self):
#         print("Animal is eating")


# class Dog(Animal):

#     def bark(self):
#         print("Dog is barking")


# dog = Dog()

# dog.eat()
# dog.bark()


# Multiple Inheritance
# class Father:

#     def skills1(self):
#         print("Father: Driving")


# class Mother:

#     def skills2(self):
#         print("Mother: Cooking")


# class Child(Father, Mother):

#     def own_skill(self):
#         print("Child: Programming")


# obj = Child()

# obj.skills1()
# obj.skills2()
# obj.own_skill()
# 


# Method Resolution Order (MRO)
# Python uses MRO (Method Resolution Order) to decide which method gets called.
# class Father:

#     def show(self):
#         print("Father method")


# class Mother:

#     def show(self):
#         print("Mother method")


# class Child(Father, Mother):
#     pass


# obj = Child()

# obj.show()
# 


# Multilevel Inheritance
# class Grandfather:

#     def house(self):
#         print("Grandfather has a house")


# class Father(Grandfather):

#     def car(self):
#         print("Father has a car")


# class Son(Father):

#     def bike(self):
#         print("Son has a bike")


# obj = Son()

# obj.house()
# obj.car()
# obj.bike()
# 


# Hierarchical Inheritance
# When multiple child classes inherit from the same parent class, it is called Hierarchical Inheritance.
# class Animal:

#     def eat(self):
#         print("Animal is eating")


# class Dog(Animal):

#     def bark(self):
#         print("Dog is barking")


# class Cat(Animal):

#     def meow(self):
#         print("Cat is meowing")


# class Cow(Animal):

#     def moaa(self):
#         print("Cow is mooing")


# dog = Dog()
# cat = Cat()
# cow = Cow()

# dog.eat()
# dog.bark()

# cat.eat()
# cat.meow()

# cow.eat()
# cow.moaa()
# 


# Hybrid Inheritance
# Hybrid inheritance is a combination of two or more types of inheritance.
# class A:

#     def show_A(self):
#         print("Class A")


# class B(A):

#     def show_B(self):
#         print("Class B")


# class C(A):

#     def show_C(self):
#         print("Class C")


# class D(B, C):

#     def show_D(self):
#         print("Class D")


# obj = D()

# obj.show_A()
# obj.show_B()
# obj.show_C()
# obj.show_D()
# 


# The super() Function
# The super() function allows a child class to access methods or constructors from its parent class according to Python's Method Resolution Order.
# class Parent:

#     def __init__(self, name):
#         self.name = name

#     def display(self):
#         print("Name:", self.name)


# class Child(Parent):

#     def __init__(self, name, age):

#         super().__init__(name)

#         self.age = age

#     def show(self):
#         print("Name:", self.name)
#         print("Age:", self.age)


# obj = Child("Rahul", 21)

# obj.show()
# 


# Using super() with a method
# class Parent:

#     def show(self):
#         print("Parent method")


# class Child(Parent):

#     def show(self):

#         super().show()

#         print("Child method")


# obj = Child()

# obj.show()
# 


# Method Overriding
# class Animal:

#     def sound(self):
#         print("Animal makes a sound")


# class Dog(Animal):

#     def sound(self):
#         print("Dog barks")


# class Cat(Animal):

#     def sound(self):
#         print("Cat meows")


# dog = Dog()
# cat = Cat()

# dog.sound()
# cat.sound()
# 


# Practical Project: Employee Management System
# class Employee:

#     def __init__(self, name, salary):

#         self.name = name
#         self.salary = salary

#     def display(self):

#         print("Employee:", self.name)
#         print("Salary:", self.salary)


# class Developer(Employee):

#     def __init__(self, name, salary, language):

#         super().__init__(name, salary)

#         self.language = language

#     def display(self):

#         super().display()

#         print("Language:", self.language)


# class Manager(Employee):

#     def __init__(self, name, salary, team_size):

#         super().__init__(name, salary)

#         self.team_size = team_size

#     def display(self):

#         super().display()

#         print("Team Size:", self.team_size)


# dev = Developer("Anshul", 60000, "Python")

# manager = Manager("Rahul", 90000, 10)


# print("Developer Details:")
# dev.display()

# print("\nManager Details:")
# manager.display()


# Encapsulation in Python
# Public Members
# class Student:

#     def __init__(self, name):
#         self.name = name

#     def display(self):
#         print("Name:", self.name)


# student = Student("Rahul")

# print(student.name)
# student.display()
# 


# Protected Members (_)
# class Student:

#     def __init__(self, name, age):
#         self.name = name
#         self._age = age


# class CollegeStudent(Student):

#     def display(self):
#         print("Name:", self.name)
#         print("Age:", self._age)


# student = CollegeStudent("Anshul", 21)

# student.display()

# print(student._age)
# 


# Private Members (__)
# class Student:

#     def __init__(self, name, marks):
#         self.name = name
#         self.__marks = marks

#     def display(self):
#         print("Name:", self.name)
#         print("Marks:", self.__marks)


# student = Student("Anshul", 95)

# student.display()

# print(student.__marks)
# 


# Getter and Setter Methods
# class Student:

#     def __init__(self, marks):
#         self.__marks = marks

#     # Getter
#     def get_marks(self):
#         return self.__marks

#     # Setter
#     def set_marks(self, marks):

#         if 0 <= marks <= 100:
#             self.__marks = marks
#         else:
#             print("Invalid Marks!")


# student = Student(85)

# print("Old Marks:", student.get_marks())

# student.set_marks(95)

# print("New Marks:", student.get_marks())

# student.set_marks(150)
# 
#  


#  Practical Project: Bank Account System 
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


# Polymorphism means one name, many forms.
# In Python, the same method, function or operator can behave differently depending on the object or data it works with.
# Method Overriding
# class Animal:

#     def sound(self):
#         print("Animal makes a sound")


# class Dog(Animal):

#     def sound(self):
#         print("Dog barks")


# class Cat(Animal):

#     def sound(self):
#         print("Cat meows")


# dog = Dog()
# cat = Cat()

# dog.sound()
# cat.sound()
# 


# Using Super() with Method Overriding
# class Animal:

#     def sound(self):
#         print("Animal makes a sound")


# class Dog(Animal):

#     def sound(self):

#         super().sound()

#         print("Dog barks")


# dog = Dog()

# dog.sound()
# 


# Method Overloading 
# class Calculator:

#     def add(self, a, b, c=0):
#         return a + b + c


# obj = Calculator()

# print(obj.add(10, 20))

# print(obj.add(10, 20, 30))
# 


# Variable-Length Arguments (*args)
# class Calculator:

#     def add(self, *args):

#         total = 0

#         for num in args:
#             total += num

#         return total


# obj = Calculator()

# print(obj.add(10, 20))

# print(obj.add(10, 20, 30))

# print(obj.add(10, 20, 30, 40))
# 


# Example Overloading
# class Number:

#     def __init__(self, value):
#         self.value = value

#     def __add__(self, other):

#         return self.value + other.value


# n1 = Number(10)
# n2 = Number(20)

# print(n1 + n2)
# 


# Adding two complex number
# class Number:

#     def __init__(self, value):
#         self.value = value

#     def __add__(self, other):

#         return self.value + other.value


# n1 = Number(10)
# n2 = Number(20)

# print(n1 + n2)


# Duck Typing 
# class Dog:

#     def sound(self):
#         print("Dog barks")


# class Cat:

#     def sound(self):
#         print("Cat meows")


# class Duck:

#     def sound(self):
#         print("Duck quacks")


# def make_sound(animal):

#     animal.sound()


# dog = Dog()
# cat = Cat()
# duck = Duck()

# make_sound(dog)
# make_sound(cat)
# make_sound(duck)
# 


#Example: Payment System 
# class Payment:

#     def pay(self, amount):
#         print("Processing Payment")


# class UPI(Payment):

#     def pay(self, amount):
#         print(f"Paid Rs.{amount} using UPI")


# class CreditCard(Payment):

#     def pay(self, amount):
#         print(f"Paid Rs.{amount} using Credit Card")


# class Cash(Payment):

#     def pay(self, amount):
#         print(f"Paid Rs.{amount} using Cash")


# payments = [
#     UPI(),
#     CreditCard(),
#     Cash()
# ]

# for payment in payments:

#     payment.pay(500)
# 


