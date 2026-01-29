"""Week 2 Day 3 exercises."""

# Lists
# Exercise 1
shopping_list = ["Apple", "Banana", "Orange"]
print(shopping_list)
print()

# Exercise 2
shopping_list.append("Grapes")
shopping_list.remove("Banana")
print(shopping_list)
print()

# Tuples
# Exercise 1
coordinates = (10, 20)
print(coordinates)
coordinates = (15, coordinates[1])
print(coordinates)
print()

# Exercise 2
fruits = ("Apple", "Orange", "Banana")
print(fruits[1])
if "Banana" in fruits:
    print("Banana is in the tuple at", fruits.index("Banana"))
print()

# Dictionaries
# Exercise 1
library = {
    "Warrior Cats": "Erin Hunter",
    "Percy Jackson": "Rick Riordan",
    "The Hobbit": "J.R.R. Tolkien"
}
print(library)
print(library["Percy Jackson"])
print()

# Exercise 2
def word_lengths(word_list):
    return {word: len(word) for word in word_list}
words = ["Pizza", "Chocolate", "Laptop"]
length = word_lengths(words)
print(length)
print()

# Sets
# Exercise 1
numbers1 = {9, 2, 8, 4, 1}
numbers2 = {5, 0, 6, 7, 3}
