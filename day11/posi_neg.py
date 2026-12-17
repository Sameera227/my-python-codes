
def rearrange(arr):
    n = len(arr)

    for i in range(n):

        # Even index should contain positive
        if i % 2 == 0 and arr[i] < 0:

            j = i + 1

            # Find next positive element
            while j < n and arr[j] < 0:
                j += 1

            if j == n:
                break

            # Right rotate elements
            temp = arr[j]

            while j > i:
                arr[j] = arr[j - 1]
                j -= 1

            arr[i] = temp

        # Odd index should contain negative
        elif i % 2 == 1 and arr[i] > 0:

            j = i + 1

            # Find next negative element
            while j < n and arr[j] > 0:
                j += 1

            if j == n:
                break

            # Right rotate elements
            temp = arr[j]

            while j > i:
                arr[j] = arr[j - 1]
                j -= 1

            arr[i] = temp

    return arr


arr = [1, 2, -3, -4, 5, -6]

print(rearrange(arr))
