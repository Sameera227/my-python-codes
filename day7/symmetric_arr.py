arr = [[1, 2], [3, 4], [5, 6], [2, 1], [4, 3]]

for i in range(len(arr)):
    for j in range(i + 1, len(arr)):
        if arr[i][0] == arr[j][1] and arr[i][1] == arr[j][0]:
            print(arr[i])
            print(arr[j])
