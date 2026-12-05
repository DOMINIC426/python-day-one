
class Employee:
    def __init__(self,name:str,salary:int):
        self.name=name
        self.__salary=salary  ###  this marks salary as the private 

    def get_salary(self):
        return self.__salary
    
    def set_salary(self,salary):
        self.__salary=salary



e = Employee(salary=500,name="Big bro")
print(e.name) 
print(f"my name is {e.name}")
e.set_salary(4000)
print(e.get_salary())


#import all
#all.greeting()

##just import greeting 
from all import greeting
greeting()