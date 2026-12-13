def remove_factors(num):
    for factor in [2, 3, 5]:
        while num % factor == 0:
            num //= factor
    return num


def can_make_equal(arr):
    first = remove_factors(arr[0])

    for num in arr:
        if remove_factors(num) != first:
            return False

    return True


arr = [50, 75, 100]

if can_make_equal(arr):
    print("Yes")
else:
    print("No")
