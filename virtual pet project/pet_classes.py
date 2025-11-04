# pet_classes.py

class Pet:
    """Base class for all pets"""
    def __init__(self, name):
        self.name = name
        self.health = 100
        self.hunger = 0
        self.energy = 100

    def feed(self):
        self.hunger -= 10
        if self.hunger < 0:
            self.hunger = 0
        print(f"{self.name} has been fed. Hunger: {self.hunger}")

    def play(self):
        self.health += 10
        self.hunger += 5
        self.energy -= 10
        print(f"{self.name} played. Health: {self.health}, Hunger: {self.hunger}, Energy: {self.energy}")

    def sleep(self):
        self.energy += 20
        if self.energy > 100:
            self.energy = 100
        print(f"{self.name} slept. Energy: {self.energy}")


# Child classes
class Dog(Pet):
    def bark(self):
        print(f"{self.name} says: Woof Woof!")

class Cat(Pet):
    def meow(self):
        print(f"{self.name} says: Meow!")

class Bird(Pet):
    def fly(self):
        print(f"{self.name} is flying high!")
