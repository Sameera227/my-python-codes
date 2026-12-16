arr1 = list(map(int, input().split()))
arr2 = list(map(int, input().split()))

n = len(arr1)
m = len(arr2)

gap = (n + m + 1) // 2

while gap > 0:

    i = 0
    j = gap

    while j < n + m:

        if i < n and j < n:
            if arr1[i] > arr1[j]:
                arr1[i], arr1[j] = arr1[j], arr1[i]

        elif i < n and j >= n:
            if arr1[i] > arr2[j-n]:
                arr1[i], arr2[j-n] = arr2[j-n], arr1[i]

        else:
            if arr2[i-n] > arr2[j-n]:
                arr2[i-n], arr2[j-n] = arr2[j-n], arr2[i-n]

        i += 1
        j += 1

    if gap == 1:
        gap = 0
    else:
        gap = (gap + 1) // 2

print(arr1)
print(arr2)
