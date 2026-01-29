# tuples_demo.py
# immutable
# Creating tuple
fruits = ("apple", "banana", "mango")

# Accessing elements
print("First fruit:", fruits[0])
print("Last fruit:", fruits[-1])
#fruits.append("grapes")  # This will raise an error since tuples are immutable

# Looping through tuple
print("\nFruits list:")
for fruit in fruits:
    print(fruit)

# Length
print("\nTotal fruits:", len(fruits))

# Check existence
if "mango" in fruits:
    print("Mango is available")

# Single element tuple
single_item = ("apple",)
print("\nType of single_item:", type(single_item))

# Convert tuple to list
fruits_list = list(fruits)
fruits_list.append("grapes")
print("\nList after adding:", fruits_list)

# Convert back to tuple
fruits_tuple = tuple(fruits_list)
print("Final tuple:", fruits_tuple)
