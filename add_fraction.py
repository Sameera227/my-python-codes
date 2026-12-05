from fractions import Fraction
a=int(input("enter a number numerator(a):"))
b=int(input("enter a number denominator(b):"))
c=int(input("enter a number numerator(c):"))
d=int(input("enter a number denominator(d):"))
t=(a*d)+(b*c)
e=b*d
q=Fraction(t,e)
print(f"{q}")
