n=int(input("enter a number:"))
s=0
for i in range(1,n):
    if n%i==0:
        s=s+i
if n<s:
    print(f"{n} is abundant number")
else:
    print(f"{n} is not abundant number")   
