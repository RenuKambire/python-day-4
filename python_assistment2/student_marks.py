# Question:
# Accept student marks and number of subjects.
# Calculate average marks.
# Handle invalid input and division by zero.
# Display success if calculation is completed.
# Always display thank-you message.

try:
    marks = float(input("Enter your marks: "))
    subjects = int(input("Enter number of subjects: "))

    average = marks / subjects

except ValueError:
    print("Invalid value")

except ZeroDivisionError:
    print("The number cannot be zero")

else:
    print("Average marks:", average)
    print("Calculation successful")

finally:
    print("Thank you")