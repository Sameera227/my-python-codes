n = input("enter binary num:")
d = 0
i = 0

while n != "":
    r = int(n[-1])
    d = d + (r * (8 ** i))
    n = n[:-1]
    i = i + 1

s = ""

while d > 0:
    r = d % 2
    s = s + str(r)
    d = d // 2

print(s[::-1])
