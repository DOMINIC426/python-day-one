
class Animal:
    def __init__(self, name, color):
        self.name = name
        self.color = color
    def eat(self):
        print(f"{self.name} is eating.")


    def general_behaviour(self):
        print("All Animals walks")

class Dog(Animal):
    pass



d= Dog("Dog","brown")
print(d.name)