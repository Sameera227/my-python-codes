def longest_palindrome(arr):
    n = len(arr)
    longest = []

    for i in range(n):
        for j in range(i, n):
            sub = arr[i:j+1]

            if sub == sub[::-1]:
                if len(sub) > len(longest):
                    longest = sub

    return longest


arr = [1, 2, 3, 2, 1, 4, 5, 5, 4]

result = longest_palindrome(arr)

print("Longest Palindrome:", result)
print("Length:", len(result))
