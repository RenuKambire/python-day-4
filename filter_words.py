words = ["apple", "cat", "banana", "dog", "elephant", "kiwi"]
length_words = filter(lambda l : len(l) > 4, words)
print(list(length_words))
