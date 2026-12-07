from abc import ABC,abstractmethod
class Shape(ABC):
    @abstractmethod
    def area():
        pass





class Reactangle( Shape):
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth

    def area(self):
        return f'the rectangle area is {self.length* self.breadth}'



class Triangle(Shape):
    def __init__(self,length,height):
        self.length=length
        self.height=height

    def area(self):
        return f'the Triangle  length is {self.length} and  height is  { self.height}'      

rect=Reactangle(4,5)
triangle=Triangle(4,5)
print(rect.area())
print(triangle.area())



