import math
def is_prime(n):
    if n<2:
        return False
    if n==2:
        return True
    else:
        for i in range(2,int(math.sqrt(n))+1):
            if n%i==0:
                return False
        return True
        

for i in range(1,101):
    if is_prime(i):
        print(i)
