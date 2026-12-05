ones = ["", "One", "Two", "Three", "Four",
        "Five", "Six", "Seven", "Eight", "Nine"]

teens = ["Ten", "Eleven", "Twelve", "Thirteen",
         "Fourteen", "Fifteen", "Sixteen",
         "Seventeen", "Eighteen", "Nineteen"]

tens = ["", "", "Twenty", "Thirty", "Forty",
        "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]


def convert(n):
    if n == 0:
        return "Zero"

    if n < 10:
        return ones[n]

    if n < 20:
        return teens[n - 10]

    if n < 100:
        return tens[n // 10] + " " + ones[n % 10]

    if n < 1000:
        return ones[n // 100] + " Hundred " + convert(n % 100)

    if n < 10000:
        return ones[n // 1000] + " Thousand " + convert(n % 1000)


n = int(input("Enter a number:"))
print(convert(n))
