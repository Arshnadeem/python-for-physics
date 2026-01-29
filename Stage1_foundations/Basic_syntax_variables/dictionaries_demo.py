# dictionaries_demo.py

# Creating dictionary
student = {
    "name": "Arsh",
    "age": 25,
    "is_student": True
}

# Access values
print("Name:", student["name"])
print("Age:", student["age"])
student["is_student"] = False
print("Is Student: ", student["is_student"])

# Safe access
print("City:", student.get("city", "Not Available"))

# Add & update
student["city"] = "Delhi"
student ["city"] = " Mumbai"
student["age"] = 26
student["course"] = "Physics"


# Remove
student.pop("is_student")
student.popitem()  # removes last inserted item
print("After removals:", student)

# Looping
print("\nStudent details:")
for key, value in student.items():
    print(key, ":", value)

# Length
print("\nTotal keys:", len(student))

# Check key
if "age1" in student:
    print("age key exists")
else:
    print("age key does not exist")
