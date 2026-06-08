# 1. Membuat Dictionary
keranjang = {
    "item1": "Buku",
    "item2": "Pena",
    "item3": "Penghapus"
}

# 2. Menggunakan popitem()
# Mengambil dan menghapus pasangan terakhir
item_terakhir = keranjang.popitem()

# 3. Menampilkan hasil
print("Item yang dikeluarkan:", item_terakhir)
print("Isi dictionary sekarang:", keranjang)