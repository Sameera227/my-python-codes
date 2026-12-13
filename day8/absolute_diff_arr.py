def min_sum_absolute_difference(arr):
    arr.sort()

    n = len(arr)
    median = arr[n // 2]

    total = 0

    for num in arr:
        total += abs(num - median)

    return total


arr = [1, 3, 9, 6]

print(min_sum_absolute_difference(arr))
