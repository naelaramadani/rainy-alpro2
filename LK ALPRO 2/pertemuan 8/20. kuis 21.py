# 1. Daftar angka tebakan dan hasil undian
tebakan = [3, 7, 11, 42, 34, 49]
undian = [5, 9, 11, 42, 3, 49]

# 2. Wadah untuk menyimpan angka yang cocok
benar = []

# 3. Proses pengecekan menggunakan perulangan dan operator 'in'
for angka in tebakan:
    if angka in undian:
        benar.append(angka)

# 4. Menampilkan hasil
print(f"Angka yang cocok: {benar}")
print(f"Total tebakan benar: {len(benar)} kali")