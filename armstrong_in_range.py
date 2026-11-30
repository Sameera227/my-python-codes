f=int(input("enter st number:"))
e=int(input("enter end number:"))
for n in range(f,e):
    t=n
    s=0
    d=len(str(n))
    while n>0:
        r=n%10
        s=s+(r**d)
        n=n//10
    if t == s :
        print(f"{t}")

