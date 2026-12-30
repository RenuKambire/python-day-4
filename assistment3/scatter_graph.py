
import matplotlib.pyplot as plt

# Question 3: Create a scatter plot of study hours vs marks.

Study_hours = [2, 3, 4, 5, 6, 7]
Marks = [40, 50, 60, 65, 80, 90]

plt.scatter(Study_hours, Marks)
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.show()
