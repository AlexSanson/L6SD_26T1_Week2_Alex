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
numbers1 = {9, 2, 5, 4, 1}
numbers2 = {5, 0, 6, 7, 2}
common_numbers = numbers1.intersection(numbers2)
if common_numbers:
    print(common_numbers)
else:
    print("No common elements")
print()

# Exercise 2
numbers3 = {9, 2, 5, 4, 1}
numbers4 = {8, 0, 3, 7, 6}
common_numbers1 = numbers3.intersection(numbers4)
if common_numbers1:
    print(common_numbers1)
else:
    print("No common elements")
print()

# Stack
# Exercise 1
stack_list = ["a", "b", "c", "d", "e"]
print("Original List:", stack_list)
reversed_list = []
while stack_list:
    reversed_list.append(stack_list.pop())
print("Reversed List:", reversed_list)
print("\n\n")

# Exercise 2
action_stack = []
def add_action(action):
    action_stack.append(action)
    print(f"Added: {action}")

def undo_action():
    if action_stack:
        undone_action = action_stack.pop()
        print(f"Undone: {undone_action}")
    else:
        print("No actions to undo")

add_action("Hello")
add_action("World")
print("Current Actions:", action_stack, "\n")
undo_action()
undo_action()
print("Current Actions:", action_stack, "\n")
add_action("Python")
print("Current Actions:", action_stack, "\n")

# Queue
# Exercise 1
todo_list = []

def add_task(task):
    todo_list.append(task)
    print(f"Added task: {task}")

def complete_task():
    if todo_list:
        completed_task = todo_list.pop(0)
        print(f"Completed task: {completed_task}")
    else:
        print("No tasks to complete")

add_task("Take out trash")
add_task("Clean room")
add_task("Do homework")
print("Current Tasks:", todo_list, "\n")
complete_task()
print("Current Tasks:", todo_list, "\n")

# Exercise 2
customer_queue = []
order_id = 1
def add_customer():
    global order_id
    customer_queue.append(f"Customer #{order_id}")
    print("Added a customer to the queue")
    order_id += 1
def serve_customer():
    if customer_queue:
        served_customer = customer_queue.pop(0)
        print(f"Served: {served_customer}")
    else:
        print("No customers to serve")

add_customer()
add_customer()
print("Current Queue:", customer_queue, "\n")
serve_customer()
serve_customer()
print("Current Queue:", customer_queue, "\n")
add_customer()
serve_customer()
print("Current Queue:", customer_queue, "\n")
