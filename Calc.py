class Calculator:

    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def sub(a, b):
        return a - b

    @staticmethod
    def mul(a, b):
        return a * b

    @staticmethod
    def div(a, b):
        return a / b


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", Calculator.add(a, b))
print("Subtraction:", Calculator.sub(a, b))
print("Multiplication:", Calculator.mul(a, b))

if b != 0:
    print("Division:", Calculator.div(a, b))
else:
    print("Division not possible")