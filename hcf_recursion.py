def hcf(a, b):
    # Base condition
    if b == 0:
        return a

    # Recursive call
    return hcf(b, a % b)


num1 = 24
num2 = 36

result = hcf(num1, num2)

print("HCF =", result)
