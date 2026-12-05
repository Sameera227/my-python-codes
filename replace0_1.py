a=input("enter a number numerator(a):")
s=""
while a!="":
    r=a[-1]
    if r=='0':
        r='1'
        s=s+r
    else:
        s=s+r

    a=a[:-1]
print(s[::-1])
