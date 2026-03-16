class Car:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model

    def display(self):
        print(f"Car: {self.brand} {self.model}")

    def __str__(self):
        return f"Car: {self.brand} {self.model}"

Car1 = Car("Toyota","Fortuner")
print(Car1)

#Note: If you not used __str__ then when you call "print(Car1)" will not print Car1 details
#Because by default, when you print() an object in Python, it shows the memory address of the object,
# unless you tell Python how to represent the object as a string.

# so can use anyone from display and __str__
#if used "display" then for print have to used "print(Car1.brand)" like that
# For __str__ can print all the details by simply printing "print(Car1)"
