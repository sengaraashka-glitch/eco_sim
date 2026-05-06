# #Eco-Sim" Evolution Simulator
# --> Inheritance: A parent Organism class. Plant and Animal inherit from it. Animal can be further split into Herbivore and Carnivore.
# --> Encapsulation: Hide the energy_level of organisms. It should only decrease over time or increase when they "eat."
# --> Interaction: A World class that contains a list of all organisms. Every "turn" in a loop, the world calls an act() method on every organism
# --> Abstraction: Define an abstract move() method—plants don't move, but animals do.
from abc import ABC, abstractmethod

class Organism(ABC):

    def __init__(self, name, energy):
        self.__energy = energy
        self.name = name

    def get_energy(self):
        return self.__energy

    def increase_energy(self, value):
        self.__energy += value

    def decrease_energy(self, value):
        self.__energy -= value

    @abstractmethod
    def move(self):
        pass

    @abstractmethod
    def act(self):
        pass

class Plant(Organism):

    def __init__(self, name):
        super().__init__(name, 20)

    def move(self):
        print(f"{self.name} does not move")

    def act(self):
        self.increase_energy(5)
        print(f"{self.name} is growing")


class Animal(Organism):

    def __init__(self, name):
        super().__init__(name, 50)

    def move(self):
        print(f"{self.name} is moving")
        self.decrease_energy(5)


class Herbivore(Animal):

    def act(self):
        self.move()
        self.increase_energy(10)
        print(f"{self.name} eats plants")


class Carnivore(Animal):

    def act(self):
        self.move()
        self.increase_energy(20)
        print(f"{self.name} hunts animals")

class World:

    def __init__(self):
        self.organisms = []

    def add(self, organism):
        self.organisms.append(organism)

    def simulate(self):
        for turn in range(20):

            print(f"\n------ Cycle {turn + 1} ------")

            for i in self.organisms:

                i.act()

                print("Energy:", i.get_energy())

                print("----------------")
world = World()

world.add(Plant("Grass"))
world.add(Herbivore("Deer"))
world.add(Carnivore("Tiger"))

world.simulate()