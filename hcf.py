n=int(input("enter first num:"))
m=int(input("enter second num:"))
if n>m:
    while m!=0:
        p=n%m
        n=m
        m=p

    print(f"{n}is hcf ")
else:
    print("please enter big number then small number")
