arr = [1, 2, 2, 3, 4, 4, 5]

non_repeating = []

for i in arr:
    if arr.count(i) == 1:
        non_repeating.append(i)

print(non_repeating)
