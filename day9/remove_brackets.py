str1 = input("Enter an algebraic expression: ")

str2 = str1.replace("(", "")
str2 = str2.replace(")", "")
str2 = str2.replace("[", "")
str2 = str2.replace("]", "")
str2 = str2.replace("{", "")
str2 = str2.replace("}", "")

print("Expression after removing brackets =", str2)
