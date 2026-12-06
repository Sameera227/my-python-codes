def generate(n, ones, zeros, current):

    # Base condition
    if len(current) == n:
        print(current)
        return

    # Add 1
    generate(n, ones + 1, zeros, current + "1")

    # Add 0 only when ones are greater than zeros
    if ones > zeros:
        generate(n, ones, zeros + 1, current + "0")


N = 3
generate(N, 0, 0, "")
