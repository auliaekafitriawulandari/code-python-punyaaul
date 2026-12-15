import random
import string

panjang = int(input("masukkan password mu: "))
karakter = karakter = string.ascii_letters + string.digits
password = ""
for i in range(panjang):
    hasil = random.choice(karakter)
    password += hasil
    print(f"pilihan acak ke-{i+1}: {hasil}")
print(f"Password kamu: {password}")
with open("password.txt", "a") as file:
        file.write(password + "\n")
