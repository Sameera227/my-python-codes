n=int(input("enter a num"))
a=0
b=1
i=0
print(f"{a}\n{b}")
while i<n-2:
    c=a+b
    a=b
    b=c
    print(f"{c}")
    i=i+1
print(f"{b}")
