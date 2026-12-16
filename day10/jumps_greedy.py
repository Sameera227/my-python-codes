arr = list(map(int, input().split()))

n = len(arr)

if n <= 1:
    print(0)
else:
    jumps = 0
    current_end = 0
    farthest = 0

    for i in range(n - 1):

        farthest = max(farthest, i + arr[i])

        if i == current_end:
            jumps += 1
            current_end = farthest

            if current_end >= n - 1:
                break

    if current_end < n - 1:
        print(-1)
    else:
        print(jumps)
