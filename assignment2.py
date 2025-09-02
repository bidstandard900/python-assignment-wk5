# Activity 2: Polymorphism Challenge!
# Parent class
class Vehicle:
    def __init__(self, name):
        self.name = name

    def move(self):
        # Generic method (to be overridden by subclasses)
        return f"{self.name} is moving..."


# Child classes
class Car(Vehicle):
    def move(self):
        return f"{self.name} is Driving 🚗"


class Plane(Vehicle):
    def move(self):
        return f"{self.name} is Flying ✈️"


class Boat(Vehicle):
    def move(self):
        return f"{self.name} is Sailing 🚤"


class Bike(Vehicle):
    def move(self):
        return f"{self.name} is Pedaling 🚴"


# Create objects
v1 = Car("Toyota")
v2 = Plane("Boeing 747")
v3 = Boat("Titanic")
v4 = Bike("Mountain Bike")

# Test polymorphism
vehicles = [v1, v2, v3, v4]

for v in vehicles:
    print(v.move())
