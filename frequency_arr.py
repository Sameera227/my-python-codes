a = [10, 20, 10, 30, 20, 10]

for i in a.copy():
    count = 0

    for j in a:
        if i == j:
            count += 1

    if count > 0:
        print(i, "=", count)
        while i in a:
            a.remove(i)

