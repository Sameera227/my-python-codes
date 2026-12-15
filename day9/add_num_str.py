str1 = input("Enter a string: ")

sum = 0

for ch in str1:
    if ch.isdigit():
        sum += int(ch)

print("Sum of numbers =", sum)
