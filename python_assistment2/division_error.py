# Question:
# Accept two numbers and divide the first by the second.
# Handle ZeroDivisionError and ValueError.
# Display a success message if no exception occurs.
# Always display the program completion message.

try:
    a = float(input("Enter your first number: "))
    b = float(input("Enter your second number: "))

    division = a / b

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Invalid value")

else:
    print("Division result:", division)
    print("Division completed successfully")

finally:
    print("Program execution completed")