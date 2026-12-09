
from abc import ABC,abstractmethod


class Vehicle(ABC):
    @abstractmethod
    def start():
        pass
class Car(Vehicle):

    def start(self):
        return f'car will  started in disiel'

    def display(self):
        return self.start()
    
class Bike(Vehicle):

    def start(self):
        return f'bike  will  started in petrol'

    def display(self):
        return self.start()


car= Car()
bike=Bike()
print(car.display())

        