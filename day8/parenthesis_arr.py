def is_balanced(s):

    stack = []

    for char in s:

        if char in "({[":
            stack.append(char)

        elif char in ")}]":

            if not stack:
                return False

            top = stack.pop()

            if (char == ')' and top != '(') or \
               (char == '}' and top != '{') or \
               (char == ']' and top != '['):
                return False

    return len(stack) == 0


s = "{[()]}"

if is_balanced(s):
    print("Balanced")
else:
    print("Not Balanced")
