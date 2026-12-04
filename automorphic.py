n=int(input("enter a number:"))
t=n
d=0
while t>0:
    re=t%10
    d=d+1
    t=t//10


p=n**2
e=n
while d>0 and e>0:
    rem=e%10
    
    r=p%10
    
    if rem==r :
        e=e//10
        p=p//10
        d=d-1
    
    else:
        print(f"{n} is not automorphic")
        break
else:
    print(f"{n} is automorphic")


    


