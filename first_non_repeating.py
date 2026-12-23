def find_non_repeating(s):
    non_repeating = []

    for char in s:
        if s.count(char) == 1:
            non_repeating.append(char)

    return non_repeating        

s = "swiss"
result = find_non_repeating(s)
print(result)  


def find_non_repeating(s):

    for char in s:
        if s.count(char) == 1:
            return char

s = "swiss"
result = find_non_repeating(s)
print(result)        