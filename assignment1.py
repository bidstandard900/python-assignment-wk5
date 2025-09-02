# Assignment 1: Design Your Own Class!

# Parent class
class Superhero:
    def __init__(self, name, power, city):
        self.name = name            # attribute (instance variable)
        self.power = power
        self.city = city

    def introduce(self):
        return f"I am {self.name}, protector of {self.city}!"

    def use_power(self):
        return f"{self.name} uses {self.power}! 💥"


# Child class (Inheritance)
class FlyingSuperhero(Superhero):
    def __init__(self, name, power, city, flying_speed):
        # call parent constructor
        super().__init__(name, power, city)
        self.flying_speed = flying_speed   # new attribute

    # Polymorphism: override method
    def use_power(self):
        return f"{self.name} flies at {self.flying_speed} km/h and uses {self.power}! 🦅"


# Another Child class
class TechSuperhero(Superhero):
    def __init__(self, name, city, gadgets):
        super().__init__(name, "advanced technology", city)
        self.gadgets = gadgets

    def show_gadgets(self):
        return f"{self.name} has gadgets: {', '.join(self.gadgets)}"


# Test the classes
hero1 = Superhero("ShadowMan", "Invisibility", "Metropolis")
hero2 = FlyingSuperhero("SkyQueen", "Wind Control", "New York", 500)
hero3 = TechSuperhero("IronTech", "Tokyo", ["Laser Blaster", "Jet Boots", "Shield"])

print(hero1.introduce())
print(hero1.use_power())

print(hero2.introduce())
print(hero2.use_power())

print(hero3.introduce())
print(hero3.use_power())
print(hero3.show_gadgets())
