# Question 1:
# Write a Python program using filter() to extract
# all even numbers from the given list.

numbers = [12, 7, 15, 20, 8, 33, 40, 11]

even_numbers = list(filter(lambda n: n % 2 == 0, numbers))

print(even_numbers)

# Output: [12, 20, 8, 40]