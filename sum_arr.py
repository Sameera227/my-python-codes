a = []

n = int(input("Enter the number of elements: "))

for i in range(n):
    num = int(input("Enter element: "))
    a.append(num)
temp=0
for i in range(len(a)):
    temp=temp+a[i]

print(temp)
