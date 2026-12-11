# Check whether a given integer reads the same forward and backward
def is_palindrome(num):
    # Preserve the original number for final comparison
    og_num = num
    rev_num = 0

    # Extract digits from right to left and build the reversed number
    while num > 0:
        last_digit = num % 10
        rev_num = rev_num * 10 + last_digit
        num = num // 10
    if og_num == rev_num:
        print("It is a Palindrome num")
    else:
        print("It is not a Palindrome num")
# Test the function with sample value 121
is_palindrome(121)
