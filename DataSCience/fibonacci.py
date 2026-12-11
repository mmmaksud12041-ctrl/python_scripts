f1 = 0
f2 = 1
n = int(input("Enter the number of terms:"))
# Print Fibonacci sequence terms and update pair values
for i in range(n+1):
    print(f1 , end = " ")
    f1 ,f2 = f2, f1 + f2
