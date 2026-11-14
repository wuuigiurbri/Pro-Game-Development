from random import randint
class Dog:
    no_of_legs= 4
    no_of_teeth= 42
    lay_eggs= False
    have_beak= False

    def bark(self):
        return "woof woof"

print(Dog.no_of_legs)

huskey= Dog()

print(huskey.no_of_legs)
print(huskey.bark())

class Bird:
    no_of_legs= 2
    no_of_teeth= False
    lay_eggs= True
    have_beak= True

    def eggs(self):
        return "you have laid", randint(1,7),"eggs"
        
    def chirp(self):
        return "chirp chirp"

eagle= Bird()

print(eagle.eggs())
print(eagle.chirp())

class Family:
    def __init__(self,first_name,last_name,age,relation):
        self.first_name= first_name
        self.last_name= last_name
        self.age= age
        self.relation= relation
    def full_name(self):
        return self.first_name + " " +self.last_name
father= Family("Bob","parr",40,"father")
print("the age of father bob is", father.age)
print("His full name is", father.full_name())
mother= Family("Mary", "parr", 38, "mother")
print("The age of mother Mary is", mother.age)
print("Her full name is", mother.full_name())