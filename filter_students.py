# Question 5:
# Write a Python program using filter() and lambda
# to select students whose marks are between 50 and 80 (inclusive).

students = [
    {"name": "Amit", "marks": 75},
    {"name": "Neha", "marks": 35},
    {"name": "Rahul", "marks": 85},
    {"name": "Priya", "marks": 45},
    {"name": "Sneha", "marks": 65}
]
marks = filter(lambda s:s["marks"]>= 50 and s["marks"] <= 80 ,students)
print(list(marks))
