def pascal(n):
    # Base condition
    if n == 1:
        return [1]

    # Get previous row
    prev = pascal(n - 1)

    # Create current row
    row = [1]

    for i in range(len(prev) - 1):
        row.append(prev[i] + prev[i + 1])

    row.append(1)

    return row


n = 5
print(pascal(n))
