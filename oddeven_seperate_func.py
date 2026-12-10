
# Q5: Separate Even and Odd Numbers Using Functions

def even_numbers(numbers):
    even_list = []
    for i in numbers:
        if i % 2 == 0:
            even_list.append(i)
    return even_list


def odd_numbers(numbers):
    odd_list = []
    for i in numbers:
        if i % 2 != 0:
            odd_list.append(i)
    return odd_list


# Main Program

numbers = [12, 7, 9, 20, 33, 46, 51, 8]

even_result = even_numbers(numbers)
odd_result = odd_numbers(numbers)

print("Even numbers:", even_result)
print("Odd numbers:", odd_result)
