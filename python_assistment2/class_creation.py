
# Question:
# Create a Student class with a constructor to initialize
# name, roll_no and marks.
# Create a display() method and display student details
# using an object.
class student:
  def __init__(self,name,roll_no,marks):
    self.name = name
    self.roll_no = roll_no
    self.marks = marks

  def display(self):
    print("name:",self.name)
    print("roll_no",self.roll_no)
    print("marks",self.marks)

s1 = student("renu",104,70)
s2 = student("yash",105,70) 
s3 = student("sam",106,80)
s1.display()
s2.display()
s3.display()