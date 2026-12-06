def reverse(num, rev=0):
    # Base condition
    if num == 0:
        return rev

    # Extract last digit
    digit = num % 10

    # Build reversed number
    rev = rev * 10 + digit

    # Recursive call
    return reverse(num // 10, rev)


num = 12345
result = reverse(num)

print("Reversed number:", result)
