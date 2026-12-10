a = []

n = int(input("Enter number of elements: "))

for i in range(n):
    num = int(input("Enter element: "))
    a.append(num)

freq = {}

for i in a:
    count = 0
    for j in a:
        if i == j:
            count += 1
    freq[i] = count

for i in range(n):
    for j in range(i + 1, n):
        if freq[a[i]] < freq[a[j]]:
            a[i], a[j] = a[j], a[i]

print("Sorted array by frequency:", a)
