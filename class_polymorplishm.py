class Car:
    def move(self):
        print("Driving on the road.")

class Boat:
    def move(self):
        print("Sailing on water.")

class Plane:
    def move(self):
        print("Flying in the sky.")

for vehicle in (Car(), Boat(), Plane()):
    vehicle.move()
