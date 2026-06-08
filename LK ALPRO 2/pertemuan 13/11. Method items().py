# 1. Membuat Dictionary
kontak = {
    "Polisi": 110,
    "Ambulans": 118,
    "Pemadam": 113
}

# 2. Mengambil pasangan kunci dan nilai menggunakan items()
semua_pasangan = kontak.items()

# 3. Menampilkan hasil items()
print("Semua Pasangan:", semua_pasangan)

# 4. Menggunakan items() dalam looping (Paling Sering Digunakan)
for instansi, nomor in kontak.items():
    print(f"Hubungi {instansi} di nomor {nomor}")