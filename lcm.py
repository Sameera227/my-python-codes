n=int(input("enter first num:"))
m=int(input("enter second num:"))
t=n*m
if n<m:
    while m!=0:
        p=n%m
        n=m
        m=p
    e=t//n
    print(f"{e}is lcm ")
else:
    print("please enter small number then big number")
