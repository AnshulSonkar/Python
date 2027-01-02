# Basic Method Overriding
# class Animal:

#     def sound(self):
#         print("Animal makes a sound")


# class Dog(Animal):

#     def sound(self):
#         print("Dog barks")


# class Cat(Animal):

#     def sound(self):
#         print("Cat meows")


# animal = Animal()
# dog = Dog()
# cat = Cat()

# animal.sound()
# dog.sound()
# cat.sound()


# Method Overriding Using super()
# class Employee:

#     def work(self):
#         print("Employee is working")


# class Developer(Employee):

#     def work(self):
#         super().work()
#         print("Developer is writing Python code")


# dev = Developer()
# dev.work()
# 


# Method Overriding with Constructors
# class Person:

#     def __init__(self, name):
#         self.name = name

#     def display(self):
#         print("Name:", self.name)


# class Student(Person):

#     def __init__(self, name, roll_no):
#         super().__init__(name)
#         self.roll_no = roll_no

#     def display(self):
#         super().display()
#         print("Roll No:", self.roll_no)


# s1 = Student("Rahul", 101)
# s1.display()
# 


# Method Overloading
# Python does not support traditional method overloading through multiple definitions of the same method name in a class.
# class Calculator:

#     def add(self, a, b):
#         return a + b

#     def add(self, a, b, c):
#         return a + b + c


# calc = Calculator()

# print(calc.add(10, 20))
# 


# Using Default Arguments
# class Calculator:

#     def add(self, a, b, c=0):
#         return a + b + c


# calc = Calculator()

# print(calc.add(10, 20))
# print(calc.add(10, 20, 30))
# 


# Using args*
# class Calculator:

#     def add(self, *numbers):

#         total = 0

#         for num in numbers:
#             total += num

#         return total


# calc = Calculator()

# print(calc.add(10, 20))
# print(calc.add(10, 20, 30))
# print(calc.add(10, 20, 30, 40))
# 


# Using Conditional logic
# class Calculator:

#     def add(self, a, b=None, c=None):

#         if b is None:
#             return a

#         elif c is None:
#             return a + b

#         else:
#             return a + b + c


# calc = Calculator()

# print(calc.add(10))
# print(calc.add(10, 20))
# print(calc.add(10, 20, 30))
# 
