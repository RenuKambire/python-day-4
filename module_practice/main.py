import number_tools

num = int(input("Enter your number: "))

even_result = number_tools.is_even(num)
square_result = number_tools.square(num)
positive_result = number_tools.is_positive(num)

if even_result:
    print("Even number")
else:
    print("Odd number")

print("Square:", square_result)

if positive_result:
    print("Positive number")
else:
    print("Zero or negative number")