class InsufficientBalanceError(Exception):
    pass

balance = 5000

try:
    amount = int(input("Enter withdrawal amount: "))

    if amount <= 0:
        raise ValueError("Amount must be greater than zero")

    if amount > balance:
        raise InsufficientBalanceError("Insufficient account balance!")

    balance = balance - amount

    print("Withdrawal successful!")
    print("Remaining balance:", balance)

except InsufficientBalanceError as e:
    print("Transaction Failed:", e)

except ValueError as e:
    print("Invalid Input:", e)

finally:
    print("Thank You for using our ATM Services!")                         # Print
    