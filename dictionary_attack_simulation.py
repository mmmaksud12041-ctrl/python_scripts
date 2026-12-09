#Dictionary Attack Simulation

#Create a list of commonly used paswords
common_password = ['123456','password','qwerty','admin123','letmein','abcxyz','welcome']

#Ask the user to enter the password they want to find
pas = input("Enter the password you want to find:")

#Initially keep found = false
found = False

#Check the common password list for entered password
for pwd in common_password:
    #Print Trying each password
    print("Trying:",pwd)
    #Check if the entered password matches with any password in the list
    if pwd == pas:
        #If found flag found as true
        found = True
        #break the loop after password match
        break
#Print that the passord is weak if the password is found
if found:
    print("Password already exists in list! Weak password")
#Else print password not found in the list
else:
    print("Password not found in the list")
