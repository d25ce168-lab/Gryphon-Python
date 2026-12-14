class Payment:
    def __init__(self, amount):
        self.amount = amount

    def pay(self):
        print(f"Processing payment of Rs.{self.amount}...")

class CreditCard(Payment):
    def __init__(self, amount, card_number):
        super().__init__(amount)
        self.card_number = card_number

    def pay(self):
        print(f"Paid Rs.{self.amount} using Credit Card ending in {self.card_number[-4:]}.")

class UPI(Payment):
    def __init__(self, amount, upi_id):
        super().__init__(amount)
        self.upi_id = upi_id

    def pay(self):
        print(f"Paid Rs.{self.amount} via UPI ({self.upi_id}).")

class Netbanking(Payment):
    def __init__(self, amount, bank_name):
        super().__init__(amount)
        self.bank_name = bank_name

    def pay(self):
        print(f"Paid Rs.{self.amount} through {self.bank_name} Netbanking.")


payments = [
    CreditCard(2500, "4111222233334444"),
    UPI(500, "rahul@okaxis"),
    Netbanking(10000, "HDFC Bank")
]

for p in payments:
    p.pay()
