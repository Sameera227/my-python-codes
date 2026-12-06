def factorial(n):
    if n == 1:
        return 1

    return n * factorial(n - 1)


def last_non_zero(n):
    fact = factorial(n)

    while fact % 10 == 0:
        fact = fact // 10

    return fact % 10


n = 5
print(last_non_zero(n))
