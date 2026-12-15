class Student:
    def __init__(self, name, m1, m2, m3):
        self.name = name
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3

    def total(self):
        return self.m1 + self.m2 + self.m3

    def percentage(self):
        return self.total() / 3

    def result(self):
        p = self.percentage()

        if p >= 75:
            return "Distinction"
        elif p >= 40:
            return "Average"
        else:
            return "Fail"

    def __str__(self):
        return (f"Name: {self.name}\n"
                f"Total: {self.total()}\n"
                f"Percentage: {self.percentage():.2f}%\n"
                f"Result: {self.result()}")


name = input("Enter student name: ")
m1 = int(input("Enter marks 1: "))
m2 = int(input("Enter marks 2: "))
m3 = int(input("Enter marks 3: "))

s = Student(name, m1, m2, m3)

print("\n--- Student Result ---")
print(s)