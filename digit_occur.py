n = int(input("Enter a number:"))
x = int(input("Enter the digit to find:"))
c = 0

while n != 0:
    r = n % 10

    if r == x:
        c = c + 1

    n = n // 10

print("Digit occurs", c, "times")
