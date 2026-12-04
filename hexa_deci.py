n=input("enter hexa num:")
i=0
s=0
flag=True
while n!="":
    r=n[-1]
    if r>='0' and r<='9':
        l=int(r)
        s=s+((16**i)*l)
        
    elif r>='A' and r<='F':
        l=ord(r)-ord('A')+10
        s=s+((16**i)*l)

    else:
        flag=False
        break
    
    n=n[:-1]
    i=i+1
        
if flag:
    print(f"{s} is decimal number")
else:
    print("enter correct hexa number in (0,9,A to F)")
       
