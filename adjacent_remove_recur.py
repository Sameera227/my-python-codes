def removeDuplicates(s):
    if len(s) <= 1:
        return s

    for i in range(len(s) - 1):
        if s[i] == s[i + 1]:
            new_str = s[:i] + s[i + 2:]
            return removeDuplicates(new_str)

    return s


s = input("Enter a string: ")
print(removeDuplicates(s))
