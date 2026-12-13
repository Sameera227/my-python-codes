def replace_rank(arr):

    sorted_arr = sorted(set(arr))

    rank = {}

    for i in range(len(sorted_arr)):
        rank[sorted_arr[i]] = i + 1

    result = []

    for num in arr:
        result.append(rank[num])

    return result


arr = [20, 15, 26, 2, 98, 6]

print(replace_rank(arr))
