# 1. Membuat Dictionary
produk = {
    "nama": "Kopi",
    "harga": 5000,
    "stok": 100
}

# 2. Mengambil semua nilai menggunakan values()
semua_nilai = produk.values()

# 3. Menampilkan daftar nilai
print("Daftar Nilai:", semua_nilai)

# 4. Menggunakan values() dalam perulangan (looping)
for nilai in produk.values():
    print("Isi data:", nilai)