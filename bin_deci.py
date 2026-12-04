n=int(input("enter binary num:"))
i=0
s=0
flag=True
while n!=0:
    r=n%10
    if r==0 or r==1:
        s=s+((2**i)*r)
        n=n//10
        i=i+1
    else:
        flag=False
        break
if flag:
    print(f"{s} is decimal number")
else:
    print("enter correct binary number in (0,1)")
       
   
