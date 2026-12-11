#Write a Python program to simulate a phishing login page for educational purposes
import hashlib    #importing hashlib library
def hash_simulation():
    email = input("Enter your email:")
    password = input("Enter your password:")
    hashed = hashlib.sha256(password.encode()).hexdigest()      #generating pasword hash for the entered password
    with open("hash.txt","a") as file:                          #Storing hashed password in a file
        file.write(f"{email}: hashed_password:{hashed}")
    print("Hash Value:",hashed)

hash_simulation()

#OP

#Write a Python programming to simulate a phishing login page that collects username and password and stores them in a file
def phishing_simulation():
    print("-------BANK LOGIN PORTAL--------")

username = input("Enter Your Username:")
password = input("Enter Your Password:")

print("\nProcessing....\n")

with open("credentials.txt","a") as file1:
    file1.write(f"{username} : {password}\n")

print("Login Failed! Please try again later.")

phishing_simulation()

