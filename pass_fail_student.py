def group_students(students):
    pass_students = []
    fail_students = []

    for name, marks in students.items():
        if marks >= 40:
            pass_students.append(name)
        else:
            fail_students.append(name)

    result = {
        "Pass": pass_students,
        "Fail": fail_students
    }

    return result


students = {
    "Riya": 75,
    "Amit": 32,
    "Sneha": 85,
    "Rahul": 25,
    "Priya": 55
}

output = group_students(students)
print(output)