def find_second_largest(number):
    largest = max(number)
    number.remove(largest)
    second = max(number)
    return second

number = [12,333,444,555,666,77,888,999]
result = find_second_largest(number)
print(result)



def find_second_largest(number):
    number.sort()

    return number[-2]

number = [1,2,34,5,6,7,89,99]
result = find_second_largest(number)
print(result)









