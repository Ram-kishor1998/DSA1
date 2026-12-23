def reverse_list(number):
    reverse = []

    reverse = int(str(number)[::-1])
    return reverse
print(reverse_list(123456))



def reverse_list(number):
    reverse = []

    for num in number:
        reverse.insert(0, num)
    return reverse

number = [1,2,3,44,5,6,7]
result = reverse_list(number)
print(result) 


def reverse_word(text):
    reverse = []

    for char in text:
        reverse.insert(0, char)

    return "".join(reverse)

text = "python"
result = reverse_word(text)
print(result) 

def reverse_words(text):
    reverse = []

    for char in text:
        reverse.insert(0, char)


    return "".join(reverse)

text = "python is coding language" 
result = reverse_words(text)
print(result)   


def reverse_string(text):
    words = text.split()
    reverse = []

    for word in words:
        reverse.insert(0, word)

    return " ".join(reverse)

words = "pyhton is the coding language"
result = reverse_string(words)
print(result)  



def reverse_string(text):
    words = text.split()
    reverse  = []

    for word in words:
        reverse.insert(0, word)

    return " ".join(reverse)

text = "ram is learner guy of automation testing "
result = reverse_string(text)
print(result)    
