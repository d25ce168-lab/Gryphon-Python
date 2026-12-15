class Student:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return "Student name: " + self.name

    def __len__(self):
        return len(self.name)

    def __del__(self):
        print("Object destroyed")

s1 = Student("Rohit")

print(s1)          
print(len(s1))     
del s1 
