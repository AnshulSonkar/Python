# Abstract Class
from abc import ABC, abstractmethod

class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass


# This will produce an error:
# animal = Animal()


# Abstract Method