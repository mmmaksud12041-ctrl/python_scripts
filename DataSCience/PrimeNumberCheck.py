# Read an integer from the user and count divisors starting from 2
num = int(input("Enter the Number:"))
count = 0
for i in range(2,num + 1):
    if num % i == 0:
        count += 1
# Classify number based on divisor count
if num == 1:
    print("It is neither a Prime nor a Composite Number")
elif count == 2:
    print("It is a Prime Number")
else:
    print("It is not a Prime Number")
