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
#OR

# Compute simple interest from principal, rate, and tenure
def simple_interest(p,r,t):
    return (p*r*t)/100

# Compute compound interest earned over tenure t
def compound_interest(p,r,t):
    compound_amount = p * (1 + r/100)**t
    return compound_amount - p

# Read inputs and display both interest calculations
p = int(input("Enter the principle amount:"))
r = float(input("Enter the rate of interest:"))
t = int(input("Enter the tenure:"))
print("Simple Interest:",simple_interest(p,r,t))
print("Compound Interest:",compound_interest(p,r,t))
