class Car:
    def __init__(self,brand,speed):
        self.brand= brand
        self.speed= speed

    def accerlate(self):
        self.speed = self.speed + 10

toyota= Car("Toyota",47)
print(f"You have a {toyota.brand} car and it's max speed is {toyota.speed}")
toyota.accerlate()
print(f"It's new max speed is {toyota.speed}")
toyota.accerlate()
print(f"It's new max speed is {toyota.speed}")