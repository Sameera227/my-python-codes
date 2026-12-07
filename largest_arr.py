a = []

n = int(input("Enter the number of elements: "))

for i in range(n):
    num = int(input("Enter element: "))
    a.append(num)

largest = a[0]

for i in range(1, len(a)):
    if a[i] > largest:
        largest = a[i]

print("Largest element:", largest)
