
def next_permutation(arr):

    n = len(arr)

    # Step 1: Find breakpoint
    i = n - 2

    while i >= 0 and arr[i] >= arr[i + 1]:
        i -= 1

    # Step 2: Find next greater element and swap
    if i >= 0:

        j = n - 1

        while arr[j] <= arr[i]:
            j -= 1

        arr[i], arr[j] = arr[j], arr[i]

    # Step 3: Reverse the remaining elements
    left = i + 1
    right = n - 1

    while left < right:
        arr[left], arr[right] = arr[right], arr[left]

        left += 1
        right -= 1

    return arr


arr = list(map(int, input("Enter array elements: ").split()))

print("Next permutation:", next_permutation(arr))
