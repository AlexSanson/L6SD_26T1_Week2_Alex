"""Week 2 Day 2 exercises."""
"""
Single Inheritance:
Animal Kingdom:
Create a class called Animal with a method make_sound. Create a subclass called Dog that inherits from Animal. 
Override the make_sound method in the Dog class to make a barking sound.

Multiple Inheritance:
Person and Skills:
Create a class called Person with attributes name and age. 
Create another class called Skills with attributes programming_skill and communication_skill. 
Now, create a class called Employee that inherits from both Person and Skills.
 
Multilevel Inheritance:
Vehicle Hierarchy:
Create a class Vehicle with a method start_engine. Create a subclass Car that inherits from Vehicle and adds a method drive. 
Finally, create another subclass ElectricCar that inherits from Car and adds a method charge_battery.
"""
from time import sleep as wait
wait(2)
# Single Inheritance
class Animal:
    def make_sound(self):
        return "Animal sound"

class Dog(Animal):
    def make_sound(self):
        return "Bark"
print()
print(Dog().make_sound())

# Multilevel Inheritance
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Skills:
    def __init__(self, programming_skill, communication_skill):
        self.programming_skill = programming_skill
        self.communication_skill = communication_skill

class Employee(Person, Skills):
    def __init__(self, name, age, programming_skill, communication_skill):
        Person.__init__(self, name, age)
        Skills.__init__(self, programming_skill, communication_skill)
    
    def display_info(self):
        return (f"Name: {self.name}, "
                f"Age: {self.age}, "
                f"Programming Skill: {self.programming_skill}, "
                f"Communication Skill: {self.communication_skill}")
print()
print(Employee("Jane", 35, 4, 8).display_info())

# Multilevel Inheritance
class Vehicle:
    def start_engine(self):
        return "Engine started"
    
class Car(Vehicle):
    def drive(self):
        return "Car is driving"

class ElectricCar(Car):
    def charge_battery(self):
        return "Battery is charging"

print()
print(ElectricCar().start_engine())
print(ElectricCar().drive())
print(ElectricCar().charge_battery())

# Scenario 1 - Zoo Animals
class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species

    def make_sound(self):
        print("Generic animal sound")

class Mammal(Animal):
    def __init__(self, name, species, fur_color):
        super().__init__(name, species)
        self.fur_color = fur_color

    def give_birth(self):
        print(f"{self.name} is giving birth")

class Bird(Animal):
    def __init__(self, name, species, feather_color):
        super().__init__(name, species)
        self.feather_color = feather_color

    def fly(self):
        print(f"{self.name} is flying")

class Reptile(Animal):
    def __init__(self, name, species, scale_type):
        super().__init__(name, species)
        self.scale_type = scale_type

    def shed_skin(self):
        print(f"{self.name} is shedding its skin")

print()
Mammal("Lion", "Panthera leo", "Golden").give_birth()
Bird("Eagle", "Aquila chrysaetos", "Brown").fly()
Reptile("Snake", "Serpentes", "Smooth").shed_skin()

# Scenario 2 - School Subjects
class Subject:
    def __init__(self, name):
        self.name = name

    def study(self):
        print(f"Studying {self.name}")

class Math(Subject):
    def __init__(self, name, difficulty_level):
        super().__init__(name)
        self.difficulty_level = difficulty_level

    def solve_problem(self):
        print(f"Solving a {self.difficulty_level} math problem")

class Language(Subject):
    def __init__(self, name, language_type):
        super().__init__(name)
        self.language_type = language_type

    def practice_language(self):
        print(f"Practicing {self.language_type} language")

class Science(Subject):
    def __init__(self, name, field):
        super().__init__(name)
        self.field = field

    def conduct_experiment(self):
        print(f"Conducting an experiment in {self.field}")

print()
Math("Algebra", "Intermediate").solve_problem()
Language("Spanish", "Modern").practice_language()
Science("Biology", "Cellular").conduct_experiment()