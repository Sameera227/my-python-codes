str1 = input("Enter the string: ")
pattern = input("Enter the pattern: ")

m = len(str1)
n = len(pattern)

dp = [[False] * (n + 1) for i in range(m + 1)]

dp[0][0] = True

for j in range(1, n + 1):
    if pattern[j - 1] == '*':
        dp[0][j] = dp[0][j - 1]

for i in range(1, m + 1):
    for j in range(1, n + 1):

        if pattern[j - 1] == '*':
            dp[i][j] = dp[i][j - 1] or dp[i - 1][j]

        elif pattern[j - 1] == '?' or str1[i - 1] == pattern[j - 1]:
            dp[i][j] = dp[i - 1][j - 1]

if dp[m][n]:
    print("Strings match")
else:
    print("Strings do not match")
