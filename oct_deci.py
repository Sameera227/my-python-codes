n=int(input("enter octal num:"))
i=0
s=0
flag=True
while n!=0:
    r=n%10
    if r>=0 and r<=7:
        s=s+((8**i)*r)
        n=n//10
        i=i+1
    else:
        flag=False
        break
if flag:
    print(f"{s} is decimal number")
else:
    print("enter correct octal number in (0,7)")
       
