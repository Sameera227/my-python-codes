arr = list(map(int, input().split()))
k = int(input())

arr.sort()

print("Kth smallest:", arr[k-1])
print("Kth largest:", arr[-k])
