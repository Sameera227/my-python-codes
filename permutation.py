def recursive(n,m):
    if m==0:
        return 1
    else:
        return n*recursive(n-1,m-1)

n=int(input("enter a number (n):"))
m=int(input("enter a number (r):"))
if n>=m and m>=0:
    q=recursive(n,m)
    print(q)
else:
    print("invalid input")
