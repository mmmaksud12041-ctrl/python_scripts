#Write a program to check password strength based on the given conditions

#Ask user to enter the password to check the password strength

password = input("Enter the password:")
special_char = ["@","$","&"]
#Flag strength as False initially

len_str = False
#Check the conditions for a strong password

#Check for the length of the password
if len(password) >= 8:
    #Flag len var to true if length matches with the condition
    len_str = True
else:
    #Else print that the legth is not appropriate
    print("The password length must be greater than or equal to 8 characters!")

#Check if the password has any digits

#Flag has digit False initially
has_digits = False

if any(c in '0123456789' for c in password):
    has_digits = True
#Else print password must contain digits
else:
    print("The password must contain digits")

#Flag has char False initially
has_char = False

#Check if the password contains special character
if any(c in "@#$%^*&" for c in password):
    has_char = True
#Else print the password must contain special characters
else:
    print("The password must contain special characters")

#Check for the strongness of the password
if len_str and has_digits and has_char:
    print("The password is strong! You can proceed.")
#Else print appropriate message
else:
    print("The password is Weak! Try strong password.")
