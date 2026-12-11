# Prompt for principal, annual interest rate, and time period in years
p = int(input("Enter the principal amount:"))
r = float(input("Enter the rate of interest per annum:"))
t = int(input("Enter the number of years:"))
# Calculate simple interest and compound interest earned
si = (p*r*t)/100
ci = p * (1 + (r/100))**t
co_in = ci - p
print("Your simple interest is :",si)
print("Your compound interest is :",co_in)
