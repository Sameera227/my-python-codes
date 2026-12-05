def power_num(a,b):
    if b==1:
        return a
    else:
        return a*power_num(a,b-1)
a = int(input("Enter base(a):"))
b = int(input("Enter exponent(b):"))
print(power_num(a,b))
