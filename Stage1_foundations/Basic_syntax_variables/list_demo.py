# lists_demo.py

# Creating lists
fruits = ["apple", "banana", "mango"]
vegitables = ["carrot", "broccolli", "spinach"]
numbers = [10, 20, 30, 30]
decimales = [1.5, 2.5, 3.5]

# Accessing elements
print(numbers)
print("First fruit:", fruits[0])
print("Last fruit:", fruits[-1])
print("First vegetable:", vegitables[0])
print("First number:", decimales[1])

# Modifying list
fruits[1] = "orange"
print("Updated fruits:", fruits)

# Adding elements
fruits.append("grapes")
fruits.insert(1, "kiwi")
vegitables.extend(["cabbage", "lettuce"])
print("\nUpdated vegetables:", vegitables)
numbers.insert(0,4)
print("After adding:", numbers)

# Removing elements
fruits.remove("apple")
fruits.pop()
print("After removing:", fruits)

# Looping
print("\nFruits list:")
for fruit in fruits:
    print(fruit)

# Length
print("\nTotal fruits:", len(fruits))
print("Total vegetables:", len(vegitables))

# Check existence
if "mango" in fruits:
    print("Mango is available")
