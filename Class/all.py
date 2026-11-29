
class Animal:
    def __init__(self, name, color):
        self.name = name
        self.color = color
    def eat(self):
        print(f"{self.name} is eating.")


    def general_behaviour(self):
        print("All Animals walks")

class Dog(Animal):
    def __init__(self, name:str, color:str,weight:int):
        super().__init__(name, color)
        self.weight=weight
        

def greeting():
    print("Hey i am method from all python")

def mood():
    print("My mood today is so nice")

def find_max(*numbers:list):
    max = numbers[0]
    for i in numbers:
        if i>numbers:
            max=i
            print(f"the maximum number is {max}")



d= Dog("Dog","brown",30)
print(d.name)



find_max(30,89)