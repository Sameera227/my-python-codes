n=int(input("enter a number (n):"))
if n >= 1:
    print("Maximum number of handshakes:", (n*(n-1))//2)
else:
    print("Invalid input")

