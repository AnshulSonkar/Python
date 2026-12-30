# Practical Mini Project: Shape Calculator
# combining polymorphism, inheritance and method overriding.

# Requirements:
# Creating a parent class Shape.
# Creating child classes Circle, Rectangle and Triangle.
# Each child class should implement area().
# Using one loop to calculate all areas.


import math


class Shape:

    def area(self):
        pass


class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def area(self):

        return math.pi * self.radius ** 2


class Rectangle(Shape):

    def __init__(self, length, width):

        self.length = length
        self.width = width

    def area(self):

        return self.length * self.width


class Triangle(Shape):

    def __init__(self, base, height):

        self.base = base
        self.height = height

    def area(self):

        return 0.5 * self.base * self.height


shapes = [

    Circle(5),

    Rectangle(10, 5),

    Triangle(8, 6)

]


for shape in shapes:

    print("Area:", round(shape.area(), 2))