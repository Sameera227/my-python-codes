def hcf(a, b):
    if b == 0:
        return a
    return hcf(b, a % b)


def lcm(a, b):
    return (a * b) // hcf(a, b)


num1 = 24
num2 = 36

result = lcm(num1, num2)

print("LCM =", result)
