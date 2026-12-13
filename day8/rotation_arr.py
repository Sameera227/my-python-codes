def left_rotate(arr, k):

    n = len(arr)
    k = k % n

    result = arr[k:] + arr[:k]

    return result


arr = [1, 2, 3, 4, 5]
k = 2

print(left_rotate(arr, k))
