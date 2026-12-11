# notebooks_Python_A3.py

#  ASSIGNMENT NO: 3 · Control Flow - Conditionals & Loops

# Use this list of recorded swim times wherever a program refers to "the times": 1:27.95 , 1:21.07 , 1:30.96 , 1:23.22 , 1:27.95 , 1:28.30

# Program 1 : Loop Through the Times

# Store the times in a list, then use a for loop to print each time on its own line.

# Store recorded swim times in a list and print each time on a separate line
l = ["1:27.95" , "1:21.07" , "1:30.96" , "1:23.22" , "1:27.95" , "1:28.30"]
for i in l:
    print(i)

# Program 2 : Find the Best Time Using a loop and an if comparison, find and print the fastest (smallest) time in the list.

# Iterate through times and print any entry matching the minimum value
for i in l:
    if i == min(l):
        print("Best time:",i)

# Program 3 :  Age Group with if / elif / else

# Store a swimmer's age in a variable, then use an if / elif / their age group using this rule: under 13 if age is less than 13 under 15 if age is less than 15 under 17 if age is less than 17 otherwise: senior Test it with an age of 12.

# Classify swimmer age into bracket tiers using chained if/elif/else conditionals
age = 12
if age < 13:
    print("Under 13")
elif age < 15:
    print("Under 15")
elif age < 17:
    print("Under 17")
else:
    print("Under 12")

# Program 4 : Number the Times

# Use a for loop with range (or an index counter) to print each time with its position numbe

# Enumerate times starting at index 1 to print 1-based position numbers
for no,i in enumerate(l,1):
    print(f"Time {no}:{i}")

# Program 5 : Count Repeats

# One time value appears more than once. Using a loop, an variable, count how many times the value if , and a counter 1:27.95 appears in the list, and print the count.

# Count occurrences of target swim time "1:27.95" using a loop and counter variable
rep_time = "1:27.95"
count = 0
for i in l:
    if i == "1:27.95":
        count += 1
print(f"1:27.95 appears {count} times")
