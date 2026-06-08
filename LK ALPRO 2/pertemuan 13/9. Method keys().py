# 1. Membuat Dictionary
peserta = {
    "nama": "Dina",
    "kelas": "A1",
    "nilai": 90
}

# 2. Mengambil semua kunci menggunakan keys()
semua_kunci = peserta.keys()

# 3. Menampilkan daftar kunci
print("Daftar Kunci:", semua_kunci)

# 4. Menggunakan keys() dalam perulangan (looping)
for kunci in peserta.keys():
    print("Kunci tersedia:", kunci)