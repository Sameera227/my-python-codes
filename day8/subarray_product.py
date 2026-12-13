def maxProduct(nums):
    max_product = nums[0]
    min_product = nums[0]
    result = nums[0]

    for i in range(1, len(nums)):
        curr = nums[i]

        # Swap max and min when current number is negative
        if curr < 0:
            max_product, min_product = min_product, max_product

        max_product = max(curr, max_product * curr)
        min_product = min(curr, min_product * curr)

        result = max(result, max_product)

    return result


nums = [2, 3, -2, 4]
print(maxProduct(nums))
