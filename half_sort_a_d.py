a = []

n = int(input("Enter the number of elements: "))

for i in range(n):
    num = int(input("Enter element: "))
    a.append(num)

mid = n // 2

first = a[:mid]
second = a[mid:]

first.sort()
second.sort(reverse=True)

result = first + second

print("Sorted array:", result)
