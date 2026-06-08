# 1. Tentukan angka rahasianya
secret_number = 914

print("Selamat datang di permainan tebak angka pesulap!")

# 2. Gunakan perulangan while untuk terus meminta input
while True:
    # Meminta user memasukkan angka (integer)
    tebakan = int(input("Masukkan angka tebakanmu: "))

    # 3. Cek apakah angka yang dimasukkan adalah angka rahasia
    if tebakan == secret_number:
        # Jika BENAR, cetak pesan sukses
        print("Selamat, Muggle! kamu bebas sekarang!")
        # 4. Gunakan break untuk menghentikan loop secara langsung
        break
    else:
        # Jika SALAH, cetak pesan ejekan dan loop akan berulang
        print("hahaha ! kamu nyangkut deh di Loop saya")

print("--- Permainan Selesai ---")