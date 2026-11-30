import math
n=int(input("enter a num"))
p=math.sqrt(n)
print(p)
if p==int(p):
    print(f"{n} is perfect square")
else:
    print(f"{n} is not perfect square")
