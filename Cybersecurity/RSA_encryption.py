def rsa_encrypt(m, p, q, e):
    #Calculate n
    n = p * q

    #Calculate ciphertext using modular exponention
    c = pow(m, e ,n)

    return n,c

p = 3
q = 11
e = 7
m = 5

n, c = rsa_encrypt(m, p, q ,e)

print(f"Modulus (n): {n}")
print(f"Origibal Message (m): {m}")
print(f"Encrypted Ciphertext (c): {c}")
