#palindrome
num=input("enter a string:")
p=num[::-1]
print(p)
if num == p:
    print("palindrome")
else:
    print("not a palindrome")
