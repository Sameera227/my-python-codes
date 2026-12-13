def sort_array(arr1, arr2):

    result = []

    # Add elements according to arr2 order
    for num in arr2:
        for x in arr1:
            if x == num:
                result.append(x)

    # Find elements not present in arr2
    remaining = []

    for num in arr1:
        if num not in arr2:
            remaining.append(num)

    # Sort remaining elements
    remaining.sort()

    result.extend(remaining)

    return result


arr1 = [2, 1, 2, 5, 7, 1, 9, 3, 6, 8, 8]
arr2 = [2, 1, 8, 3]

print(sort_array(arr1, arr2))
