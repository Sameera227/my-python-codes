import math

def left_rotate(arr, d):

    n = len(arr)

    d = d % n

    gcd = math.gcd(n, d)

    for i in range(gcd):

        temp = arr[i]
        j = i

        while True:

            k = j + d

            if k >= n:
                k = k - n

            if k == i:
                break

            arr[j] = arr[k]

            j = k

        arr[j] = temp

    return arr


arr = [1, 2, 3, 4, 5, 6]
d = 2

print(left_rotate(arr, d))
