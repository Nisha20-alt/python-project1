class Person:
    def __init__(self,name, age):
        self.name = name
        self._age = age
        self.__salary= 5000

    def get_salary(self):
        return self.__salary

    def __str__(self):
        return f"Person: {self.name} {self._age} {self.__salary}"

P1 = Person("Nisha",27)
print(P1.name)
print(P1._age)
print(P1.get_salary())

print(P1)   #can do like that also

