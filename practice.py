


class Student:
   
    def __init__(self,name,age,marks):
      
     self.name=name
     self.age=age
     self.marks=marks


    def display_details(self):
      return f'{self.name} age is {self.age} the marks is {self.marks}'

    def check_result(self):
        if self.marks>=35:
           return f'{self.name} get passMarks'
        else:
           return f'{self.name} get failMarks'

    def update_marks(self,new_marks):
        self.marks=new_marks
    def calculate_grade(self):
           if self.marks>90:
               print("A")
           elif self.marks>=75:
               print("B")
           elif self.marks>=50:
               print("C")
           else:
               print("Fail")
                  
                   
      
student1=Student("tharun",23,89)
student2=Student("arun",13,29)
print(student1.display_details())
student1.update_marks(90)
student1.calculate_grade()



 




