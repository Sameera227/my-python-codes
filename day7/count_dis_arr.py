arr = [1, 2, 2, 3, 4, 4, 5]

distinct = []

for i in arr:
    if i not in distinct:
        distinct.append(i)

print(len(distinct))
