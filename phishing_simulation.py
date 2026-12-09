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

