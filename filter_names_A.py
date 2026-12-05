# Question 4:
# Write a Python program using filter() and lambda
# to select students whose names start with the letter A.

students = [
    {"name": "Amit", "marks": 75},
    {"name": "Neha", "marks": 35},
    {"name": "Anjali", "marks": 85},
    {"name": "Priya", "marks": 45}
]

selected_students = list(filter(lambda s: s["name"].startswith("A"), students))

print(selected_students)