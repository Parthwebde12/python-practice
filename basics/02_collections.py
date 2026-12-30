"""02 - Collections: lists, tuples, sets, dicts, shallow vs deep copy."""

import copy

print("=== 1. Lists (ordered, changeable, allows duplicates) ===")
fruits = ["apple", "banana", "cherry"]
fruits.append("mango")
fruits[1] = "grape"
print("  fruits :", fruits)
print("  first  :", fruits[0], "| last:", fruits[-1])

nums = [1, 2, 3, 4, 5]
print("  doubled:", [n * 2 for n in nums])
print("  evens  :", [n for n in nums if n % 2 == 0])

print("\n=== 2. Tuples (ordered, NOT changeable) ===")
# Great for fixed data like coordinates or unpacking multiple values
point = (10, 20)
x, y = point
print(f"  x={x}, y={y}")

print("\n=== 3. Sets (unordered, unique items only) ===")
tags = ["python", "sql", "python", "api", "sql"]
print("  unique:", sorted(set(tags)))

team_a = {"python", "sql", "git"}
team_b = {"python", "docker", "git"}
print("  both  :", sorted(team_a & team_b))
print("  only A:", sorted(team_a - team_b))

print("\n=== 4. Dictionaries (key -> value pairs) ===")
student = {"name": "Riya", "age": 22, "grade": "A"}
print("  name:", student["name"])
print("  city (safe .get):", student.get("city", "Not provided"))
for key, value in student.items():
    print(f"    {key}: {value}")

print("\n=== 5. Shallow Copy vs Deep Copy ===")
# Shallow copy: new outer list, SHARES the inner lists
# Deep copy   : new outer list AND separate copies of every inner list
orig = [["a", "b"], ["c", "d"]]
shallow = copy.copy(orig)
deep = copy.deepcopy(orig)

orig[0].append("NEW")
print("  orig   :", orig)
print("  shallow:", shallow, "<- changed too (shared inner list)")
print("  deep   :", deep, "<- untouched (independent copy)")
