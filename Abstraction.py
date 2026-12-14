from abc import ABC, abstractmethod

# Abstract Class (Blueprint)
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

# Child Class 1
class Square(Shape):
    def area(self):
        print("Square area = side * side")

# Child Class 2
class Circle(Shape):
    def area(self):
        print("Circle area = 3.14 * r * r")

# s = Shape()   # Error! Cannot create object of abstract class

sq = Square()
sq.area()       # Output: Square area = side * side

c = Circle()
c.area()        # Output: Circle area = 3.14 * r * r
