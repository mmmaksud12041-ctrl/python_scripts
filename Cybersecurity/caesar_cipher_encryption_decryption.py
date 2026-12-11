#Write a program to encrypt a message using Caesar Cipher
def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = 65 if char.isupper() else 97
            result += chr((ord(char) - base + shift) % 26 + base)      #Encrypting the message using caesar cipher
        else:
            result += char
    return result
message = "HELLO WORLD"
shift = 3
print("Encrypted:", caesar_encrypt(message,shift)) 



#Write a program to decrypt a Caesar Cipher message
def caesar_decrypt(cipher_text, shift):
    result = ""
    for char in cipher_text:
        if char.isalpha():
            base = 65 if char.isupper()else 97
            result += chr((ord(char) - base - shift) % 26 + base)     #Decrypting the message using caesar cipher
        else:
            result += char
    return result
cipher = "KHOOR ZRUOG"
shift = 3
print("Decrypted:",caesar_decrypt(cipher,shift))
