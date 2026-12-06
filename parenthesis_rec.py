def generate(n, open_count, close_count, result, current):

    # Base condition
    if len(current) == 2 * n:
        result.append(current)
        return

    # Add opening parenthesis
    if open_count < n:
        generate(n, open_count + 1, close_count,
                 result, current + "(")

    # Add closing parenthesis
    if close_count < open_count:
        generate(n, open_count, close_count + 1,
                 result, current + ")")


def parentheses(n):
    result = []
    generate(n, 0, 0, result, "")
    return result


N = 3
print(parentheses(N))
