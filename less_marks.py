# Question 6:
# Select students who scored less than 50 marks
# using filter() and lambda.

students = [
    {"name": "Amit", "marks": 75},
    {"name": "Neha", "marks": 35},
    {"name": "Rahul", "marks": 85},
    {"name": "Priya", "marks": 45},
    {"name": "Sneha", "marks": 65}
]

# Write your code below:
less_marks = filter(lambda s:s["marks"] < 50,students)
print(list(less_marks))