#Activity 1
# Parent class
class Animal:
    def __init__(self, species):
        self.species = species

    def eat(self):
        print(f"The {self.species} is eating ")

    def sleep(self):
        print(f"The {self.species} is sleeping ")

# child class
class Cow(Animal):
    def __init__(self, breed, colour, temperament):
        # call parent constructor
        super().__init__("cow")
        self.breed = breed
        self.colour = colour
        self.temperament = temperament

    def run(self):   # extra method
        print(f"The {self.colour} {self.breed} cow is running ")

    # Example of polymorphism (overriding eat)
    def eat(self):
        print(f"The {self.breed} cow is chewing grass ")


# Creating objects
cow1 = Cow("Ayrshire", "Brown", "Calm")
cow2 = Cow("Holstein", "Black and White", "Playful")

# Using methods
cow1.eat()       # Polymorphism in action,the first eat has been overriden
cow1.sleep()
cow1.run()

cow2.eat()
cow2.run()



#Activity 2: Polymorphism Challenge!

class Snake:
    def move(self):
        return "Slither"
class Goats:
    def move(self):
        return "walk"
class Dove:
    def move(self):
        return "fly"
for animals in [Snake(),Goats(),Dove()]:
    print(animals.move())