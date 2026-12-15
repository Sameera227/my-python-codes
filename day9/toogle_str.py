str1 = input("Enter a string: ")
str2 = ""

for ch in str1:
    if ch.isupper():
        str2 += ch.lower()
    elif ch.islower():
        str2 += ch.upper()
    else:
        str2 += ch

print("Toggled string =", str2)
