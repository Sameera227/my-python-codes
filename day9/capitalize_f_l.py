str1 = input("Enter a string: ")

words = str1.split()
result = []

for word in words:
    if len(word) == 1:
        result.append(word.upper())
    else:
        word = word[0].upper() + word[1:-1] + word[-1].upper()
        result.append(word)

str2 = " ".join(result)

print("Result =", str2)
