class BankAccount:
    def __init__(self, account_number, account_type, initial_balance, pin):
        self.account_number = account_number   # Public attribute
        self._account_type = account_type      # Protected attribute
        self.__balance = 0                     # Private attribute
        self.__pin = None                      # Private attribute

        # Validate initial setup
        if initial_balance >= 0:
            self.__balance = initial_balance
        else:
            print("Initial balance cannot be negative. Setting balance to Rs.0.")

        if self.__is_valid_pin_format(pin):
            self.__pin = pin
        else:
            raise ValueError("PIN must be a 4-digit number.")

    # Helper method for PIN format validation (Private)
    def __is_valid_pin_format(self, pin):
        return isinstance(pin, int) and 1000 <= pin <= 9999

    # Verify PIN method
    def verify_pin(self, entered_pin):
        return entered_pin == self.__pin

    # Deposit Money (with transaction validation)
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited Rs.{amount}. New Balance: Rs.{self.__balance}")
        else:
            print("Transaction Failed: Deposit amount must be greater than Rs.0.")

    # Withdraw Money (with PIN and balance validation)
    def withdraw(self, amount, entered_pin):
        if not self.verify_pin(entered_pin):
            print("Transaction Failed: Incorrect PIN.")
            return

        if amount <= 0:
            print("Transaction Failed: Withdrawal amount must be greater than Rs.0.")
        elif amount > self.__balance:
            print("Transaction Failed: Insufficient balance.")
        else:
            self.__balance -= amount
            print(f"Withdrew Rs.{amount}. Remaining Balance: Rs.{self.__balance}")

    # Check Balance (Getter with PIN verification)
    def check_balance(self, entered_pin):
        if self.verify_pin(entered_pin):
            print(f"Available Balance: Rs.{self.__balance}")
        else:
            print("Access Denied: Incorrect PIN.")

    # Change PIN (Setter with old PIN and format validation)
    def change_pin(self, old_pin, new_pin):
        if not self.verify_pin(old_pin):
            print("PIN Change Failed: Incorrect current PIN.")
        elif not self.__is_valid_pin_format(new_pin):
            print("PIN Change Failed: New PIN must be a 4-digit number.")
        elif old_pin == new_pin:
            print("PIN Change Failed: New PIN cannot be the same as the old PIN.")
        else:
            self.__pin = new_pin
            print("PIN changed successfully.")

    # Display Account Info (Hides sensitive private data)
    def display_account_info(self):
        print("\n--- Account Information ---")
        print(f"Account Number : {self.account_number}")
        print(f"Account Type   : {self._account_type}")
        print("Balance        : [HIDDEN - Verify PIN to view]")
        print("PIN            : ****")
        print("---------------------------\n")


# --- Example Usage ---
# 1. Create account
acc = BankAccount("ACC1001", "Savings", 5000, 1234)

# 2. Display account info
acc.display_account_info()

# 3. Deposit money
acc.deposit(2000)       # Valid
acc.deposit(-500)       # Invalid transaction

# 4. Withdraw money
acc.withdraw(1500, 9999) # Wrong PIN
acc.withdraw(8000, 1234) # Insufficient balance
acc.withdraw(1500, 1234) # Valid withdrawal

# 5. Check balance
acc.check_balance(1234)

# 6. Change PIN
acc.change_pin(1234, 5678)
acc.check_balance(5678)  # Check with new PIN

# 7. Prevent direct modification of private balance and pin
acc.__balance = 999999   # Creates a new dummy attribute; does NOT change real private balance
acc.__pin = 1111         # Creates a new dummy attribute; does NOT change real private PIN

print("\nAfter attempting direct modification:")
acc.check_balance(5678)  # Real balance is still Rs.5500 and PIN is still 5678
