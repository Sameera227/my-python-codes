a = []

n = int(input("Enter the number of elements: "))

for i in range(n):
    num = int(input("Enter element: "))
    a.append(num)

smallest = a[0]
largest = a[0]

for i in range(1, len(a)):
    if a[i] < smallest:
        smallest = a[i]

    if a[i] > largest:
        largest = a[i]

print("Smallest element:", smallest)
print("Largest element:", largest)
