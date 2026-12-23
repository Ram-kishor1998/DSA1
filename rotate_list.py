def rotate_lists(number, k):
    if len(number) < 0:
        return number

    for num in range(k):
        last = number.pop()
        number.insert(0, last)

    return number

number = [1,2,3,4,5,6,7]
result = rotate_lists(number,2)
print(result)    

