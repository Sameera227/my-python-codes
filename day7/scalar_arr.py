A = [1, 3, -5]
B = [-2, 4, 1]

A.sort()
B.sort(reverse=True)

result = 0

for i in range(len(A)):
    result += A[i] * B[i]

print(result)
