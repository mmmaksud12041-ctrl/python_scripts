Store this sentence in a variable: So long, and thanks for all the fish.
# 

# Split sentence by whitespace and by commas into lists of substrings
sen = "So long, and thanks for all the fish."
space_split = sen.split()
comma_split = sen.split(",")
print(space_split)
print(comma_split)

# Program 5 — Extract Data into Variables
# 

# Starting from the filename below, break it apart and store each piece in its own variable. Darius-13-100m-Fly.txt
# 

# Remove .txt extension and split hyphen-separated fields into individual variables
filename = "Darius-13-100m-Fly.txt"
rem_txt = filename.replace(".txt","")
spl = rem_txt.split("-")
swimmer_name = spl[0]
age = spl[1]
group = spl[2]
distance = spl[3]
print(swimmer_name,age,group,distance)
