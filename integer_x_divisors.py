n = int(input("Enter N:"))
x = int(input("Enter X:"))

count = 0

for i in range(1, n + 1):
    c = 0

    for j in range(1, i + 1):
        if i % j == 0:
            c = c + 1

    if c == x:
        count = count + 1

print("Count =", count)
