
class Error:
    def __init__(self,x,y):
        self.x=x
        self.y=y
     
    def divide(self):
      try:
        z=self.x/self.y
      except  Exception:
        print("cannot divide by zero")
      else:
         print("no error")
      finally:
        print("cannot cause program error")

error=Error(10,2)
error.divide()
