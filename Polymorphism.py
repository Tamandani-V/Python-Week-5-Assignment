class Vehicle:
    def move(self):
        print("Moving...")

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")

car = Car()
plane = Plane()
boat = Boat()

# Using polymorphism to call move on each
vehicles = [car, plane, boat]
for vehicle in vehicles:
    vehicle.move()
