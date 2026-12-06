

class Person:

    def __init__(self,name):
         self.name=name


    def get_name(self):
        return f'{self.name}'
    
    def introduce(self):
        return f'My name is  {self.name}'


class Location:

    def __init__(self,name,place):
         self.name=name
         self.place=place


    def get_name(self):
        return f'{self.name}'
    
    def area(self):
        return f'My name is  {self.name} and loaction is {self.place}'

    
class Student(Person,Location):
    def __init__(self,name,department):
         super().__init__(name)
         self.department=department


    def message(self):
        return "hello"
    
    def introduce(self):
            return super().introduce()
    def area(self):
         return super().area()

person=Person("tharun prakash")
location=Location("tharun","Arani")
student=Student("tharun","CSE")

print(student.area())
    
