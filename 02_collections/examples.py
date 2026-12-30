"""Topic 02: Lists, Tuples, Sets & Dictionaries — beginner-friendly examples."""

import copy

print("=== 1. Lists (ordered, changeable, allows duplicates) ===")
fruits = ["apple", "banana", "mango"]
fruits.append("orange")        # add to the end
fruits[1] = "grape"            # change an item by index
print("fruits:", fruits)
print("first item:", fruits[0])
print("last item:", fruits[-1])

# List comprehension: a short way to build a new list from an old one
numbers = [1, 2, 3, 4, 5]
doubled = [n * 2 for n in numbers]
evens = [n for n in numbers if n % 2 == 0]
print("doubled:", doubled)
print("evens:", evens)


print("\n=== 2. Tuples (ordered, NOT changeable) ===")
# Use a tuple for values that should stay fixed, like (x, y) coordinates.
point = (10, 20)
x, y = point  # unpacking
print(f"x={x}, y={y}")


print("\n=== 3. Sets (unordered, unique items only) ===")
# Sets automatically remove duplicates.
raw_tags = ["python", "sql", "python", "api", "sql"]
unique_tags = set(raw_tags)
print("unique_tags:", unique_tags)

# Sets are great for comparing two groups
team_a = {"python", "sql", "git"}
team_b = {"python", "docker", "git"}
print("in both teams:", team_a & team_b)
print("only in team_a:", team_a - team_b)


print("\n=== 4. Dictionaries (key -> value pairs) ===")
student = {
    "name": "Riya",
    "age": 22,
    "course": "Python",
}
print("student name:", student["name"])

# Safe lookup with .get() avoids KeyError if a key is missing
print("student city:", student.get("city", "Not provided"))

# Adding and updating keys
student["grade"] = "A"
student["age"] = 23

# Looping over keys and values
for key, value in student.items():
    print(f"  {key}: {value}")


print("\n=== 5. Shallow Copy vs Deep Copy ===")
# A shallow copy only copies the outer list. Inner lists are still shared!
original = [["a", "b"], ["c", "d"]]
shallow = copy.copy(original)
deep = copy.deepcopy(original)

original[0].append("NEW")
print("original:", original)
print("shallow :", shallow, "<- inner list changed too!")
print("deep    :", deep, "<- completely separate")
