def is_prime(num):
    if num < 2:
        return False

    for i in range(2, num):
        if num % i == 0:
            return False

    return True


n = int(input("Enter a number: "))

for i in range(2, n):
    if is_prime(i) and is_prime(n - i):
        print(n, "=", i, "+", n - i)
        break
else:
    print("Cannot be expressed as sum of two prime numbers")
