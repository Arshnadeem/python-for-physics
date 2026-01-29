# sets_demo.py

# Creating sets
fruits = {"apple", "banana", "mango"}
numbers = {1, 2, 3, 4, 4, 5}

print("Fruits:", fruits)
print("Numbers :", numbers)

# Empty set
empty_set = set()
empty_map = {}
empty_map[1] = 'ARSH'
print("Empty map:", empty_map)
print("Empty set:", empty_set)
empty_set.add(10)
print("After adding an element:", empty_set)

# Add elements
fruits.add("grapes")
fruits.update(["orange", "kiwi"])
print("\nAfter adding:", fruits)

# Remove elements
fruits.remove("banana")  # raises error if not found
fruits.discard("pear")  # no error
print("After removing:", fruits)

# Looping
print("\nFruits list:")
for fruit in fruits:
    print(fruit)

# Membership check
if "mango" in fruits:
    print("\nMango is available")

# Set operations
set1 = {1, 2, 3}
set2 = {3, 4, 5}

print("\nUnion:", set1 | set2)
print("Intersection:", set1 & set2)
print("Difference:", set1 - set2)
