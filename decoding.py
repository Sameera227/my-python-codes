def count_decodings(s):
    if len(s) == 0:
        return 1

    if s[0] == '0':
        return 0

    count = count_decodings(s[1:])

    if len(s) >= 2 and int(s[:2]) <= 26:
        count += count_decodings(s[2:])

    return count


s = input("Enter digit sequence: ")

print("Number of possible decodings:", count_decodings(s))
