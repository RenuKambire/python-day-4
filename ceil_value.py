
# Question:
# Write a Python program to accept the number
# of products and calculate the number of boxes
# required if each box holds 5 products.
# Use the math.ceil() function.

import math

products = int(input("Enter the number of products: "))

required_boxes = products / 5

ceil_value = math.ceil(required_boxes)

print("Required boxes:", ceil_value)
