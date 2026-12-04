def friendly_pair(num):
    s=0
    for i in range(1,num+1):
        if num%i==0:
            s=s+i
    return s

def recursive(l,nu,m,pu):
    if (l/nu)==(m/pu):
        return True
    return False
    

n=int(input("enter first num:"))
p=int(input("enter second num:"))

l=friendly_pair(n)
m=friendly_pair(p)

if(recursive(l,n,m,p)):
    print("friendly pair")
else:
    print("not a friendly pair")
