def swap(arr, fi, si, d):

    for i in range(d):
        arr[fi + i], arr[si + i] = arr[si + i], arr[fi + i]


def left_rotate(arr, d):

    n = len(arr)

    if d == 0 or d == n:
        return arr

    d = d % n

    A = d
    B = n - d

    while A != B:

        if A < B:
            swap(arr, d - A, d + B - A, A)
            B = B - A

        else:
            swap(arr, d - A, d, B)
            A = A - B

    swap(arr, d - A, d, A)

    return arr


arr = [1, 2, 3, 4, 5, 6, 7]
d = 2

print(left_rotate(arr, d))
