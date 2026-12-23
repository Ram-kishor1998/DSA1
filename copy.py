def copy_lists(number):
    copied = number.copy()
    return copied

number = [1,2,3,4,5,6]
new_list = copy_lists(number)
print("original_list", number)
print("copy_list", new_list)