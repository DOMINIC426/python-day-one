
class Employee:
    def __init__(self,name:str,salary:int):
        self.name=name
        self.__salary=salary  ###  this marks salary as the private 

    def get_salary(self):
        return self.__salary



e = Employee("Dominic",5000)
print(e.name) 
print(e.get_salary())

