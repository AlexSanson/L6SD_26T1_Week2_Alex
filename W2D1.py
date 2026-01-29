"""Week 2 Day 1 exercises."""

"""
Classes and Objects:
Class Creation:
Create a class named Car. Define it with basic attributes like make, model, and year. Initialize an object of this class and print its attributes.

Object Methods:
Add a method called start_engine to the Car class that prints a message indicating the engine has started. Call this method for the previously created object.

Constructor Method:
Modify the Car class to include a constructor method that initializes the make, model, and year attributes when an object is created. Create a new object using this constructor.

Default Values in Constructor:
Extend the Car class to have default values for the make and model attributes in the constructor. Create an object without providing values for these attributes.

Multiple Objects:
Create three different Car objects, each with different make, model, and year values. Print the details of each car.
 

Destructor and Cleanup:
Destructor Method:
Add a destructor method to the Car class that prints a message when a car object is deleted. Delete one of the car objects and observe the message.

Object Cleanup:
Create a class called Person with attributes name and age. Add a method to the class that prints the person's details. Create a Person object, print its details, and then delete the object.

Simple Object Cleanup:
Create a class called Task with an attribute description representing a task. Implement a method called complete that prints a message when the task is marked as complete. When you no longer need a task object, call a method cleanup that prints a message simulating the cleanup of resources associated with the task. Delete the task object and observe the cleanup message.
 

Constructors and Initialization:
Parameterized Constructor:
Create a class named Rectangle with attributes length and width. Include a constructor that accepts values for length and width when an object is created. Create an object using this parameterized constructor.

Constructor Overloading:
Modify the Rectangle class to include constructor overloading. Implement a default constructor that sets both length and width to 1 if no values are provided. Create objects using both the parameterized and default constructors.
"""

class Car:
    def __init__(self, make="N/A", model="N/A", year=0000):
        self.make = make
        self.model = model
        self.year = year

    def start_engine(self):
        print(f"{self.year} {self.make} {self.model} engine has started.")
    
    def print_attributes(self):
        print(f"Car attributes: {self.year} {self.make} {self.model}")
    
    def __del__(self):
        print(f"The {self.year} {self.make} {self.model} has been destroyed.")

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def print_info(self):
        print(f"Person details: Name - {self.name}, Age - {self.age}")

    def __del__(self):
        print(f"Person {self.name} has been deleted.")

class Task:
    def __init__(self, description):
        self.description = description

    def complete(self):
        print(f"Task '{self.description}' has been completed.")

    def cleanup(self):
        print(f"Cleaning up resources for task '{self.description}'.")

    def __del__(self):
        self.cleanup()
        print(f"Task '{self.description}' has been deleted.")

class Rectangle:
    def __init__(self, length=1, width=1):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

car1 = Car("Toyota", "Corolla", 2020)
car2 = Car("Tesla", "Model S", 2022)
car3 = Car("Honda", "Civic", 2019)

print()

print("Car 1:")
car1.print_attributes()
car1.start_engine()

print("\nCar 2:")
car2.print_attributes()
car2.start_engine()

print("\nCar 3:")
car3.print_attributes()
car3.start_engine()

print()

del car2

print()

person1 = Person("Bob", 31)
person1.print_info()
del person1