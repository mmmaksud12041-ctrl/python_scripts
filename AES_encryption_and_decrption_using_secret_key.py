#Install first: pip install pycryptodome
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad,unpad

key = b'SECRETKEY1234567'      #encryption and decryption key

cipher = AES.new(key, AES.MODE_ECB)      #encryption mode
message = b'HELLO WORLD'

encrypted = cipher.encrypt(pad(message, AES.block_size))      #encryption
print("Encrypted Data:", encrypted)

decrypted = unpad(cipher.decrypt(encrypted), AES.block_size)      #decryption
print("Decrypted Data:",decrypted.decode())
