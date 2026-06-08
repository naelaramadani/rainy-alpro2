secret_number = 108  # Kamu bisa ganti angka rahasianya di sini

print("""
+================================+
| Selamat Datang di Game Pesulap |
| Tebak angka rahasia saya!      |
+================================+
""")

# Mulai perulangan
while True:
    # Meminta input user (harus integer)
    tebakan = int(input("Masukkan angka tebakanmu: "))

    # Cek apakah tebakan benar
    if tebakan == secret_number:
        print("Selamat, Muggle! kamu bebas sekarang!")
        break  # Ini adalah pintu keluar dari loop!
    else:
        print("hahaha ! kamu nyangkut deh di Loop saya")