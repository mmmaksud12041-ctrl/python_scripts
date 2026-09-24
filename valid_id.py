# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())
for i in range(n):
    valid_id = input()

#check how many uppercase letter are in valid_id
    al_count = 0
    for i in valid_id:
        if i.isupper():
            al_count += 1

#check how many digits are in valid_id
    di_count = 0
    for i in valid_id:
        if i.isdigit():
            di_count += 1
        

    alphanum = False
    if valid_id.isalnum():
        alphanum = True        

    repeat = True
    if len(set(valid_id)) == len(valid_id):
        repeat = False
    
    length = 0
    if len(valid_id) == 10:
        length = 10
    
    if (al_count >= 2) and (di_count >= 3) and (alphanum)  and (not repeat) and (length == 10):
        print("Valid")        
    else:
        print("Invalid")
