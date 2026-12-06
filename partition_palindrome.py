def is_palindrome(s, left, right):
    if left >= right:
        return True

    if s[left] != s[right]:
        return False

    return is_palindrome(s, left + 1, right - 1)


def partition(s, start, current, result):

    # Base condition
    if start == len(s):
        result.append(current.copy())
        return

    for i in range(start, len(s)):

        # Check palindrome using recursion
        if is_palindrome(s, start, i):

            current.append(s[start:i+1])

            # Recursive call
            partition(s, i + 1, current, result)

            # Backtracking
            current.pop()


s = "aab"
result = []

partition(s, 0, [], result)

print(result)
