import math
n=int(input("enter a num"))
for i in range(1,n+1):
    if n%i==0:
        #print(i)
        if i<=1:
            continue
        if i==2:
            print(i)
        else:
            t=i
            q=True
            for j in range(2,int(math.sqrt(t))+1):
                if t%j==0:
                    q=False
                    break
            if q: 
                print(t)
            
