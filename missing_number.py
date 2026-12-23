def find_missing_number(number):
    n = len(number) + 1
    missing = []

    for num in range(1, n+1):
        if num not in missing:
            missing.append(num)

    return missing 

number = [1,2,3,4,5,6,7]
result = find_missing_number(number)
print(result)       
