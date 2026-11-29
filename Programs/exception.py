
try:
    age = int(input("Enter your age: "))
    print("Your age is "+age)
except ValueError:
    print("Enter only numbers")
except ArithmeticError:
    print("Do it well Exception will handle it ")
except ZeroDivisionError:
    print("You cannot divide by zero")
except TypeError:
    print("Type error")

##print(sum(30+49))