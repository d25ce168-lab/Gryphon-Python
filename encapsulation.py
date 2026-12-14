class BankAccount:
    def __init__(self, account_holder, balance, pin):
        self.account_holder = account_holder  
        self._bank_branch = "Ahmedabad Main"  
        self.__balance = balance              
        self.__pin = pin                      

    def get_balance(self, entered_pin):
        if entered_pin == self.__pin:
            print(f"Available Balance: Rs.{self.__balance}")
        else:
            print("Invalid PIN! Access denied.")

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited Rs.{amount}.")
        else:
            print("Deposit amount must be positive.")


acc = BankAccount("Aarav", 5000, 1234)

print("Holder:", acc.account_holder)

acc.get_balance(9999)  
acc.get_balance(1234)  
