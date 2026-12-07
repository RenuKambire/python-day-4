
# Question:
# Write a Python program to accept a decimal
# discount value from the user and round it down
# to the nearest whole number using math.floor().

import math

value = float(input("Enter your discount value: "))

discount_value = math.floor(value)

print("Rounded discount value:", discount_value)
