# Question 3:
# Write a Python program using filter() and lambda
# to select students who scored more than 60 marks.

students = [
    {"name": "Amit", "marks": 75},
    {"name": "Neha", "marks": 35},
    {"name": "Rahul", "marks": 85},
    {"name": "Priya", "marks": 45},
    {"name": "Sneha", "marks": 90}
]

selected_students = list(filter(lambda s: s["marks"] > 60, students))

print(selected_students)

# Output:
# [
#   {'name': 'Amit', 'marks': 75},
#   {'name': 'Rahul', 'marks': 85},
#   {'name': 'Sneha', 'marks': 90}
# ]