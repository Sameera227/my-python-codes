
def longest_consecutive(arr):

    nums = set(arr)
    longest = 0

    for num in nums:

        # Check whether num is the starting point
        if num - 1 not in nums:

            current_num = num
            count = 1

            # Count consecutive numbers
            while current_num + 1 in nums:

                current_num += 1
                count += 1

            longest = max(longest, count)

    return longest


# User input
arr = list(map(int, input("Enter array elements: ").split()))

print("Longest consecutive subsequence:", longest_consecutive(arr))
