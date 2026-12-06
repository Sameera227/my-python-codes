def string_length(s):
    # Base condition
    if s == "":
        return 0

    # Recursive call
    return 1 + string_length(s[1:])


text = "python"

result = string_length(text)

print("Length of the string:", result)
