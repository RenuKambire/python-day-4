
# Question:
# Create an Employee class.
# Initialize name and private salary.
# Create get_salary() and set_salary() methods.
# Accept only positive salary values.
# Create an object and demonstrate both methods.
class Employee:
  def __init__(self,name,salary):
    self.name = name
    self.__salary = salary

  def get_salary(self):
    return self.__salary

  def set_salary(self,new_salary):
    if new_salary > 0:
      self.__salary = new_salary
    else:
      print("Invalid salary")

e1 = Employee("Renu",20000)
e1.set_salary(25000)
print(e1.get_salary())

