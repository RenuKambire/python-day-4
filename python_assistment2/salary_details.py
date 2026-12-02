class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Name:",self.name)
        print("Salary:",self.salary)


class Department:
    def __init__(self):
        self.employee = []

    def add_employee(self,emp):
        self.employee.append(emp)

    def display_emp(self):
        for emp in self.employee:
            emp.display()


# Main program
e1 = Employee("Renu",20000)
e2 = Employee("Siddhi",25000)

d1 = Department()

d1.add_employee(e1)
d1.add_employee(e2)

d1.display_emp()