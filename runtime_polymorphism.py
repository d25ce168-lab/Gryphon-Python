class Animal:
    def speak(self):
        print("Animal makes a sound")

class Dog(Animal):
    def speak(self):
        print("Dog barks: Woof!")

class Cat(Animal):
    def speak(self):
        print("Cat meows: Meow!")

pet = [Dog(), Cat()]

for pet in [Dog(), Cat()]:
    pet.speak()
