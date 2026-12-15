str1 = input("Enter a string: ")

str2 = ""

for ch in str1:
    if ch.lower() not in 'aeiou':
        str2 += ch

print("String after removing vowels =", str2)
