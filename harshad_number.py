n=int(input("enter a number:"))
if n>0:
    t=n
    s=0
    while t>0:
        re=t%10
        s=s+re
        t=t//10
    if n%s==0:
        print("harshad number")
    else:
        print("not a harshad number")
else:
    print("please enter positive number")
