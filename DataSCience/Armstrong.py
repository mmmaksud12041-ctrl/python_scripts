# Read a number and check if it equals the sum of its digits raised to the digit count
num = int(input("Enter the number:"))
og = num
sum = 0
digits = len(str(num))

# Sum each digit raised to the total number of digits
while num > 0:
    digit = num % 10
    sum = sum + digit ** digits
    num = num // 10

if og == sum:
    print("The number is an Armstrong Number")
else:
    print("The number is not an Armstrong Number")
