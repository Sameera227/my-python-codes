ch = input("Enter a character: ")

if ch.lower() in 'aeiou':
    print("Vowel")
elif ch.isalpha() and len(ch) == 1:
    print("Consonant")
else:
    print("Invalid input")
