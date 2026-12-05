n=int(input("enter a integer:"))
if n==0:
    print(1)
else:
    n=abs(n)
    c=0
    while n!=0:
        r=n%10
        c=c+1
        n=n//10
    print(c)
