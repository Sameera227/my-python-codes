def largest(arr, n):
    # Base condition
    if n == 1:
        return arr[0]

    # Recursive call
    max_element = largest(arr, n - 1)

    # Compare last element with maximum
    if arr[n - 1] < max_element:
        return arr[n - 1]
    else:
        return max_element


# Main program
arr = [10, 25, 5, 40, 15]

result = largest(arr, len(arr))

print("Smallest element:", result)
