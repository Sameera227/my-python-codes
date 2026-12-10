arr = [1, 2, 3, 2, 4, 5, 3, 6]

seen = set()
repeating = set()

for i in arr:
    if i in seen:
        repeating.add(i)
    else:
        seen.add(i)

print(list(repeating))
