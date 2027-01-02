# Abstract Class
from abc import ABC, abstractmethod

class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass


# This will produce an error:
# animal = Animal()


# Abstract Method
from abc import ABC, abstractmethod

class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):

    def sound(self):
        print("Dog barks")


class Cat(Animal):

    def sound(self):
        print("Cat meows")


dog = Dog()
cat = Cat()

dog.sound()
cat.sound()


# Abstract class with constructor
from abc import ABC, abstractmethod

class Vehicle(ABC):

    def __init__(self, brand):
        self.brand = brand

    def show_brand(self):
        print("Brand:", self.brand)

    @abstractmethod
    def start(self):
        pass


class Car(Vehicle):

    def start(self):
        print("Car starts with a key")


class Bike(Vehicle):

    def start(self):
        print("Bike starts with a button")


car = Car("Toyota")
bike = Bike("Honda")

car.show_brand()
car.start()

print()

bike.show_brand()
bike.start()


# Abstract Method with a body
from abc import ABC, abstractmethod

class Employee(ABC):

    @abstractmethod
    def work(self):
        print("Employee is working")


class Developer(Employee):

    def work(self):
        super().work()
        print("Developer is writing Python code")


dev = Developer()
dev.work()


# 