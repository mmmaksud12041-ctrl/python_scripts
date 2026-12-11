# notebooks_Python_A2.py

# ASSIGNMENT No:2  Data Structures — Lists, Tuples, Sets & Dictionaries

# Use this list of recorded swim times wherever a program refers to "the times": 1:27.95 , 1:21.07 , 1:30.96 , 1:23.22 , 1:27.95 , 1:28.30

# Program 1 : Work with a List

# Store the six times above in a list variable, then:

# Store swim times as strings in a list and inspect first, last, slice, and length
time = ["1:27.95", "1:21.07", "1:30.96", "1:23.22", "1:27.95", "1:28.30"]
print(time[0])
print(time[-1])
print(time[0:3])
print(len(time))

# Program 2 : Sorted & Unique

# Using the same list of times: Print the times in sorted order. Print the number of unique times

# Print lexicographically sorted times and the count of distinct entries via a set
time = ["1:27.95", "1:21.07", "1:30.96", "1:23.22", "1:27.95", "1:28.30"]
print(sorted(time))
print(len(set(time)))

# Program 3

# Create a two-part tuple holding a swimmers name and age group, e.g. and 13 . Print the name (first slot) and the age group (second slot) separately. Darius Make a list of three such tuples (three swimmers) and print how many tuples the list contains.

# Create swimmer (name, age) tuples, group them in a list, and display elements and list size
t1 = ("Darius",13)
t2 = ("John",17)
t3 = ("Rohan",19)
tl = [t1,t2,t3]
print(t1[0])
print(t1[1])
print(t2[0])
print(t2[1])
print(t3[0])
print(t3[1])
print(len(tl))

# Program 4 : Dictionary

# Build a dictionary that maps each swimmers name to their age group, for at least three swimmers (name = key, age group = value).

# Map swimmer names to age groups in a dictionary and inspect a value, keys, and values
dic = {"Darius":13, "John":17, "Rohan":19}
print(dic["John"])
print(dic.keys())
print(dic.values())

# Program 5 : Unique Names with a Set

# Given a list of swimmer names that contains duplicates (make your own list with at least one repeated name), build a unique collection of names using a set. Print the unique names in sorted order and print how many unique names there are.

# Deduplicate swimmer names using a set, print sorted unique names, and print count
names = ["Rohan","Aurora","Carl","Darius","Carl","John","Aurora"]
s = set(names)
print(sorted(s))
print(len(s))
