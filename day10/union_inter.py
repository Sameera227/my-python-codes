a = list(map(int, input().split()))
b = list(map(int, input().split()))

union = sorted(set(a) | set(b))
intersection = sorted(set(a) & set(b))

print("Union:", union)
print("Intersection:", intersection)
