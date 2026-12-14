class Father:
    def gardening(self):
        print("Father Enjoys gardening.")

class Mother:
    def cooking(self):
        print("Mother Enjoys cooking.")

class Child(Father, Mother):
    def sports(self):
        print("Child Enjoys playing sports.")

kid = Child()

kid.gardening()  
kid.cooking()    
kid.sports()
