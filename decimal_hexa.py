n=int(input("enter decimal num:"))
s=""
while n>0:
    r=n%16
    if r >= 10:
        s = s + chr(r - 10 + ord('A'))
    else:
        s=s+str(r)
    n=n//16
print(s[::-1])
