class Bank:
    balance= 1000
    def __init__(self):
        self.balance = 1000

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Your new balance is {self.balance}")
        else:
            print("Deposit amount must be greater than 0.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be greater than 0.")
        elif self.balance >= amount:
            self.balance -= amount
            print(f"Your new balance is {self.balance}")
        else:
            print("You do not have enough money to withdraw")

user= Bank()

while True:
    print("------Bank Menu------\n"
    "1. Deposit money\n"
    "2. Withdraw Money\n"
    "3. Exit")
    option = int(input("Please select 1, 2 or 3:"))
    if option == 1:
        deposit = int(input("How much money do you want to deposit:"))
        if deposit > 0:
            newamount = deposit + user.balance
            print(f"Your new balance is {newamount}")
            user.balance = newamount
        else:
            print("You have to give a number greater than 0")
    elif option == 2:
        withdraw = int(input("How much money do you want to withdraw:"))
        if withdraw > 0:
            if user.balance >= withdraw:
                remainder = user.balance - withdraw
                print(f"Your new balance is {remainder}")
                user.balance = remainder
            else:
                print("You do not have enough money to withdraw")
        else:
            print("You have to give a number greater than 0")
    elif option == 3:
        print("Thank you for using Bank!")
        break
    else:
        print("That was not an option.\n"
        "Please select 1, 2 or 3")