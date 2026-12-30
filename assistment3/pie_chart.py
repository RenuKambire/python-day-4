
import matplotlib.pyplot as plt

subjects = ["Python", "SQL", "Java", "Maths"]
marks = [30, 25, 20, 25]

plt.pie(marks, labels=subjects, autopct="%1.1f%%")

plt.title("Subject Marks Distribution")
plt.show()
"""
%	Starts percentage formatting
1	Minimum width
.1	One digit after decimal
f	Floating-point number
%%	Displays the actual % symbol

Syntax	Example output
"""