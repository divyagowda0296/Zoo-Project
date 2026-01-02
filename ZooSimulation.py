from abc import ABC, abstractmethod
import random

class Animal(ABC):
    def __init__(self, name, age, energy=100):
        self.name = name
        self.age = age
        self.energy = energy
        self.alive = True

    def change_energy(self, amount):

        self.energy += amount
        self.energy = min(self.energy, 100)

        if self.energy <= 0:
            self.energy = 0
            self.alive = False
            print(f"{self.name} has died due to exhaustion.")

    def sleep(self):
        print(f"{self.name} is sleeping.")
        self.change_energy(+20)

    @abstractmethod
    def eat(self, zoo):
        pass

    @abstractmethod
    def act(self, zoo):
        pass



class Herbivore(Animal):
    def eat(self, zoo):
        print(f"{self.name} eats plants.")
        self.change_energy(+15)


class Carnivore(Animal):
    def eat(self, zoo):
        prey = zoo.get_random_herbivore()
        if prey:
            print(f"{self.name} hunts and eats {prey.name}.")
            prey.alive = False
            zoo.remove_animal(prey)
            self.change_energy(+30)
        else:
            print(f"{self.name} finds no prey.")
            self.change_energy(-10)



class Lion(Carnivore):
    def act(self, zoo):
        if self.energy < 40:
            self.eat(zoo)
        else:
            print(f"{self.name} is resting.")
            self.change_energy(-5)


class Deer(Herbivore):
    def act(self, zoo):
        print(f"{self.name} is playing peacefully.")
        self.change_energy(-10)


class Elephant(Herbivore):
    def act(self, zoo):
        print(f"{self.name} is slowly walking and eating.")
        self.change_energy(-5)


class Visitor:
    def __init__(self, name):
        self.name = name

    def feed_animal(self, animal):
        if animal.alive:
            print(f"{self.name} feeds {animal.name}.")
            animal.change_energy(+10)
        else:
            print(f"{animal.name} is no longer alive.")


class Zoo:
    def __init__(self, animals, visitors):
        self.animals = animals
        self.visitors = visitors
        self.day = 1

    def get_random_herbivore(self):
        herbivores = [
            a for a in self.animals
            if isinstance(a, Herbivore) and a.alive
        ]
        return random.choice(herbivores) if herbivores else None

    def remove_animal(self, animal):
        if animal in self.animals:
            self.animals.remove(animal)

    def simulate_day(self):
        print(f"\n--- Day {self.day} Begins ---")

     
        for animal in self.animals[:]:
            if animal.alive:
                animal.act(self)

      
        for visitor in self.visitors:
            if self.animals:
                animal = random.choice(self.animals)
                visitor.feed_animal(animal)

        for animal in self.animals:
            if animal.alive:
                animal.sleep()

        self.print_status()
        self.day += 1

    def print_status(self):
        print("\nZoo Status:")
        for animal in self.animals:
            print(f"{animal.name} | Energy: {animal.energy} | Alive: {animal.alive}")



if __name__ == "__main__":
    #
    simba = Lion("Simba", 5)
    ellie = Elephant("Ellie", 10)
    dearie = Deer("Dearie", 3)

    
    divya = Visitor("Divya")
    suneel = Visitor("Suneel")

   
    zoo = Zoo(
        animals=[simba, ellie, dearie],
        visitors=[divya, suneel]
    )

    for _ in range(3):
        zoo.simulate_day()
