
def find_pairs(arr, target):
    seen = set()
    pairs = []

    for num in arr:
        needed = target - num

        if needed in seen:
            pairs.append((needed, num))

        seen.add(num)

    return pairs


arr = [1, 2, 3, 4, 5, 6]
target = 7

print(find_pairs(arr, target))
