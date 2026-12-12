
from AgeNotEligibleError import AgeNotEligibleError


class Error:
    ageclass=AgeNotEligibleError
    def __init__(self,x,y,age):
        self.x=x
        self.y=y
        self.age=age


    def check_age(self,age):
       try:
          self.ageclass.check_valid(age)
       except Exception as e:
          print(e,type(e))
          return f'age is not elgibile'
       else:
          return "age is elgibile"
             
          
    def divide(self):
      try:
        z=self.x/self.y

      except  Exception:
        print("cannot divide by zero")
      else:
         print("no error")
      finally:
        print("cannot cause program error")
    

error=Error(10,2,19)
# error.divide()

print(error.check_age(19))
