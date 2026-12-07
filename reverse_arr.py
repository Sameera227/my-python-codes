a = []

n = int(input("Enter the number of elements: "))

for i in range(n):
    num = int(input("Enter element: "))
    a.append(num)

print(a)
print(a[::-1])
