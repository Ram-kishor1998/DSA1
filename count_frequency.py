def word_frequency(text):
    frequency = {}
    words = text.lower().split()

    for word in words:
        if word in frequency:
            frequency[word] +=1
        else:
            frequency[word] = 1

    return frequency

text = "python is the easy language"
result = word_frequency(text)
print(result)            



def word_frequency(text):
    frequency = {}

    for char in text:
        if char in frequency:
            frequency[char] += 1
        else:
            frequency[char] = 1

    return frequency

text = "aaasssdddffgghjjkkhhgffddssas"
result = word_frequency(text)
print(result)            