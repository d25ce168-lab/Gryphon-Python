products = [
    ("HP Laptop", 50000, 2),
    ("Samsung Mobile", 20000, 3),
    ("Dell Mouse", 500, 5)
]

total_price = lambda price, quantity: price * quantity

products.sort(key=lambda x: x[1])

for name, price, quantity in products:
    print("Product:", name)
    print("Price:", price)
    print("Quantity:", quantity)
    print("Total:", total_price(price, quantity))
    print()