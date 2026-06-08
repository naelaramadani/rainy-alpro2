# 1. Membuat Dictionary awal
stok_buah = {"apel": 10, "jeruk": 5}

# 2. Menggunakan update() untuk menambah dan mengubah data
# - "mangga" adalah data baru (ditambahkan)
# - "apel" sudah ada (nilainya diperbarui)
stok_buah.update({"mangga": 15, "apel": 25})

# 3. Menampilkan hasil
print("Stok Terbaru:", stok_buah)