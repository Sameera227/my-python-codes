#positive and negative number
p=int(input("enter a num:"))
if p>0:
    print("positive")
else:
    print("negative")

# even or odd
if p%2==0:
    print("even")
else:
    print("odd")


#sum of first n numbers
a=int(input("enter last num:"))
n=0
for i in range(1,a+1,1):
    n=n+i
print(n)

#sum of nums in range
f=int(input("enter start num:"))
m=0
for i in range(f,a+1):
    m=m+i
print(m)


#greatest of two nums
q=int(input("enter a num:"))
r=int(input("enter a num:"))
if q>r :
    print(f"{q}is greater")
else:
    print(f"{r}is greater")


#greatest of three nums
e=int(input("enter a num:"))
if q>r and q>e:
     print(f"{q}is greater")
elif r>q and r>e:
     print(f"{r}is greater")
else:
     print(f"{e}is greater")

#leap year
y=int(input("enter a year:"))
if(y%400==0 or (y%4==0 and y%100 != 0)):
    print(f"{y} is leap year")
else:
    print(f"{y} is not a leap year")

#prime num
import math 
w=int(input("enter a num:"))

if w<=1:
    print(f"{w} is not prime")
elif w==2:
    print(f"{w} is prime")
else:  
    v=True
    for i in range(2,int(math.sqrt(w)+1)):
        if w%i==0:
            v=False
    if v:
        print(f"{w} is prime")

#prime in range
import math 
d=int(input("enter a st num:"))
c=int(input("enter a end num:"))
for b in range(d,c+1):
    if b<=1:
       # print(f"{b} is not prime")
       pass
    elif b==2:
        print(f"{b}")
    else:  
        x=True
        for i in range(2,int(math.sqrt(b)+1)):
            if b%i==0:
                x=False
        if x:
            print(f"{b}")

#sum of digits
num=int(input("enter a num"))
sum=0
while num>0:
    re=num%10
    sum=sum+re
    num=num//10
    
print(int(sum))
