# Question:
# Write a Python program to accept a student's age.
# If age is below 18, raise ValueError with a message.
# If age is valid, display registration successful.
# Display thank-you message regardless of the exception.

try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise ValueError("Not eligible for registration")

except ValueError as e:
    print(e)

else:
    print("Registration successful")

finally:
    print("Thank you for using the program")