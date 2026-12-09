# Question 11:
# Select words having an even number of characters
# AND not starting with the letter 'b'.

words = ["apple", "banana", "kiwi", "mango", "grapes", "orange", "berry"]

fruits = filter(
    lambda w: len(w) % 2 == 0 and not w.startswith("b"),
    words
)

print(list(fruits))