class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    # Getter
    @property
    def marks(self):
        return self.__marks

    # Setter
    @marks.setter
    def marks(self, new_marks):
        if 0 <= new_marks <= 100:
            self.__marks = new_marks
        else:
            print("Invalid marks! Must be between 0 and 100.")

s = Student("Riya", 85)

print("Current Marks:", s.marks)  # Calls getter automatically -> 85
s.marks = 150                     # Calls setter automatically -> Invalid marks!
s.marks = 95                      # Calls setter automatically -> Updates to 95
print("Updated Marks:", s.marks)  # Output: 95
