class Employee:
    def __init__(self,name,employee_id,salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary

    def display(self):
        print("Name:",self.name)
        print("Employee ID:",self.employee_id)
        print("Salary:",self.salary)

    def annual_salary(self):
        annual = self.salary * 12
        print("Annual Salary:",annual)


# Main program
e1 = Employee("renu",101,20000)
e2 = Employee("siddhi",102,25000)

e1.display()
e1.annual_salary()

e2.display()
e2.annual_salary()