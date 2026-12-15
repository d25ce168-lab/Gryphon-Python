def __init__(self, account_number, holder_name,
             account_type, balance=0):

    self.account_number = account_number
    self.holder_name = holder_name
    self.account_type = account_type
    self.balance = balance

def deposit(self, amount):

    if amount > 0:
        self.balance += amount
        print("Amount deposited successfully")
    else:
        print("Invalid amount")

def withdraw(self, amount):

    if amount <= 0:
        print("Invalid amount")

    elif amount > self.balance:
        print("Insufficient balance")

    else:
        self.balance -= amount
        print("Amount withdrawn successfully")

def check_balance(self):

    print("Current Balance:", self.balance)

def display_account(self):

    print("Account Number:", self.account_number)
    print("Account Holder:", self.holder_name)
    print("Account Type:", self.account_type)
    print("Balance:", self.balance)
