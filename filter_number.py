def greater_than_10(number):
    return number > 10

number = [1,2,34,56,35,678]
result = list(filter(greater_than_10, number))
print(result)

def name_startwith_a(names):
    return names.startswith("A")

names = ["Ankit","Pinki","kusham","poonam"]
result = list(filter(name_startwith_a, names))
print(result)
