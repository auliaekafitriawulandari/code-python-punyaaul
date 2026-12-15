import random
import time

skor = 6
def set_skor(nilai_baru):
    global skor
    skor = nilai_baru

for ronde in range(3):
    set_skor
    print("memutar dadu")
    time.sleep(1)
    dadu = random.randint(1, 6)
    print(f"dadu keluar: {dadu}")
    if dadu % 2 == 0:
        jenis = "genap"
    else:
        jenis = "ganjil"

    tebakan = input("gantil atau genap? ").lower()
    print("tebakan mu: ", tebakan)
    if tebakan == jenis:
        print("benar!")
        skor += 1
    else:
        print("salah")
print("Memutar dadu...")
time.sleep(1)  # jeda 1 detik biar seru
dadu = random.randint(1, 6)
print(f"Dadu keluar: {dadu}")  # opsional, biar tahu hasilnya

