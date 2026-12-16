arr = list(map(int, input().split()))

max_sum = arr[0]
current_sum = 0

for i in arr:
    current_sum += i

    if current_sum > max_sum:
        max_sum = current_sum

    if current_sum < 0:
        current_sum = 0

print("Largest sum:", max_sum)
