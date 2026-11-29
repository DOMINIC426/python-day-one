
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
        



d= Dog("Dog","brown",30)
print(d.name)