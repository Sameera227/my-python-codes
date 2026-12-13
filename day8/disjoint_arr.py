def are_disjoint(arr1, arr2):
    set1 = set(arr1)

    for num in arr2:
        if num in set1:
            return False

    return True


arr1 = [1, 2, 3, 4]
arr2 = [5, 6, 7, 8]

if are_disjoint(arr1, arr2):
    print("Arrays are Disjoint")
else:
    print("Arrays are Not Disjoint")
