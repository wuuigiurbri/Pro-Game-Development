class Student:
    name= ""
    age= 12
    grade=9
    schoolname= "Dine High"
    address= "Wino knowd boulevard"

    def __init__(self):
        print("Making a new student")

    def change_details(self):
        print("Enter your age: ")
        self.age= int(input())
        self.grade= int(input("Enter your grade: "))
        self.name= input("Enter your name:")

    def show_details(self):
        print(f"The detail of the student are\n name: {self.name}\n age: {self.age}\n grade: {self.grade}")

person= Student()
person.show_details()
person.change_details()
person.show_details()
