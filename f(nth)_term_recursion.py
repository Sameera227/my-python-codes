def calculate(n, start=1, term=1):
    if term > n:
        return 0

    product = 1
    for i in range(start, start + term):
        product *= i

    return product + calculate(n, start + term, term + 1)


print(calculate(3))
