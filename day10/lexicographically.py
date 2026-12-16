def permute(s, ans=""):

    if len(s) == 0:
        print(ans)
        return

    for i in range(len(s)):

        if i > 0 and s[i] == s[i-1]:
            continue

        permute(s[:i] + s[i+1:], ans + s[i])


s = input()
s = ''.join(sorted(s))

permute(s)
