class Animal:
    def eat(self):
        print("Eating food...")

class Mammal(Animal):
    def walk(self):
        print("Walking on legs...")

class Dog(Mammal):
    def bark(self):
        print("Barking: Woof! Woof!")

my_dog = Dog()

my_dog.eat()  
my_dog.walk()
my_dog.bark() 