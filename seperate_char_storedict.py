def character_frequency(word):
    frequency = {}

    for i in word:
        if i in frequency:
            frequency[i] += 1
        else:
            frequency[i] = 1

    return frequency


word = "programming"
result = character_frequency(word)
print(result)