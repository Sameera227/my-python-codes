def subset_sum(arr, index, current_sum):
    # Base condition
    if index == len(arr):
        print(current_sum, end=" ")
        return

    # Include the current element
    subset_sum(arr, index + 1, current_sum + arr[index])

    # Exclude the current element
    subset_sum(arr, index + 1, current_sum)


arr = [2, 3]

subset_sum(arr, 0, 0)
