def factorial(n):

    # Base condition
    if n == 0 or n == 1:
        return 1

    # Recursive call
    return n * factorial(n - 1)


n = 5
print(factorial(n))
