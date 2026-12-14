class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Insufficient balance")

acc1 = BankAccount(1000)
acc2 = BankAccount(500)

acc1.deposit(500)
acc1.withdraw(200)
print("Account 1:", acc1.balance)

acc2.withdraw(800)  
acc2.deposit(300)
print("Account 2:", acc2.balance)  