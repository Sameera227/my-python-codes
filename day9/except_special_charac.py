str1 = input("Enter a string: ")

str2 = ""

for ch in str1:
    if ch.isalpha():
        str2 += ch

print("String after removing special characters =", str2)
