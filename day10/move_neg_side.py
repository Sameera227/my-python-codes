arr = list(map(int, input().split()))

neg = []
pos = []

for i in arr:
    if i < 0:
        neg.append(i)
    else:
        pos.append(i)

arr = neg + pos

print(*arr)
