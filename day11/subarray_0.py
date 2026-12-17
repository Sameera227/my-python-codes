
def has_zero_sum(arr):
    seen = set()
    prefix_sum = 0

    for num in arr:
        prefix_sum += num

        # Check if sum is zero
        if prefix_sum == 0:
            return True

        # Check if prefix sum already exists
        if prefix_sum in seen:
            return True

        seen.add(prefix_sum)

    return False


arr = [4, 2, -3, 1, 6]

print(has_zero_sum(arr))
