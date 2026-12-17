
def find_elements(arr, k):

    candidates = {}

    # First pass: Find potential candidates
    for num in arr:

        if num in candidates:
            candidates[num] += 1

        elif len(candidates) < k - 1:
            candidates[num] = 1

        else:
            # Decrease all candidate counts
            remove = []

            for key in candidates:
                candidates[key] -= 1

                if candidates[key] == 0:
                    remove.append(key)

            # Remove candidates with zero count
            for key in remove:
                del candidates[key]

    # Second pass: Verify actual frequencies
    result = []

    for num in candidates:

        count = arr.count(num)

        if count > len(arr) // k:
            result.append(num)

    return result


# Driver code
arr = [1, 2, 3, 4, 1, 2, 3, 4, 4, 3, 4]
k = 4

print(find_elements(arr, k))
