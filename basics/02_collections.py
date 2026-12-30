"""02 - Collections: lists, tuples, sets, dicts, shallow vs deep copy."""

import copy

# List (ordered, changeable)
fruits = ["apple", "banana"]
fruits.append("mango")
print("List:", fruits)
print("Doubled:", [n * 2 for n in [1, 2, 3]])

# Tuple (ordered, NOT changeable)
point = (10, 20)
x, y = point
print(f"Tuple unpacked: x={x}, y={y}")

# Set (unique items only)
print("Unique:", set(["a", "b", "a", "c"]))

# Dict (key -> value)
student = {"name": "Riya", "grade": "A"}
print("Dict get:", student.get("city", "Unknown"))

# Shallow copy shares inner lists; deep copy makes full separate copies
orig = [["a"], ["b"]]
shallow = copy.copy(orig)
deep = copy.deepcopy(orig)
orig[0].append("NEW")
print("shallow:", shallow)  # changed too!
print("deep   :", deep)     # untouched
