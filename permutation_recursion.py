def permutation(s, start):

    if start == len(s):
        print("".join(s))
        return

    for i in range(start, len(s)):

        s[start], s[i] = s[i], s[start]

        permutation(s, start + 1)

        s[start], s[i] = s[i], s[start]


s = "ABC"
permutation(list(s), 0)
