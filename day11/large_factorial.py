
def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result *= i

    return result


n = 25
print(factorial(n))
