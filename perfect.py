n=int(input("enter a num"))
s=0
t=n
for i in range(1,n):
    if n%i==0:
        s=s+i
if s == t:
    print(f"{t} is perfect")
else:
    print(f"{t} is not perfect")
