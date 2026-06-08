# 1. Tuple awal
buah = ("apel", "jeruk", "mangga")

# 2. Konversi ke List agar bisa diubah
buah_list = list(buah)

# 3. Ubah isinya (misal: jeruk diganti pisang)
buah_list[1] = "pisang"

# 4. Kembalikan ke Tuple
buah = tuple(buah_list)

print(buah) 
# Output: ('apel', 'pisang', 'mangga')