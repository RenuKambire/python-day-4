
def count_frequency(numbers):
    frequency = {}

    for num in numbers:
        if num in frequency:
            frequency[num] += 1
        else:
            frequency[num] = 1

    return frequency


numbers = [10, 20, 10, 30, 20, 10, 40]

result = count_frequency(numbers)
print(result)