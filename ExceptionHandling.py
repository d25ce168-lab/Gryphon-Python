balance = 10000

try:
    amount = int(input("Enter withdrawal amount: "))

    if amount <= 0:
        raise ValueError("Enter a valid amount")

    if amount > balance:
        raise Exception("Insufficient balance")

    balance = balance - amount

    print("Withdrawal Successful!")
    print("Remaining Balance:", balance)

except ValueError as e:
    print("Invalid Input:", e)

except Exception as e:
    print("Error:", e)

finally:
    print("Thank you for using ATM!")