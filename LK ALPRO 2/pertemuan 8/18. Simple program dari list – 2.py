# 1. Membuat List Kosong
keranjang = []

# 2. Menambahkan Barang (Append)
keranjang.append("Susu")
keranjang.append("Roti")
keranjang.append("Apel")
keranjang.append("Cokelat")

print(f"Isi keranjang saat ini: {keranjang}")

# 3. Menghapus Barang tertentu (Remove)
# Misal: Kita batal beli 'Roti'
if "Roti" in keranjang:
    keranjang.remove("Roti")
    print("Roti telah dihapus dari keranjang.")

# 4. Mengecek Panjang List (Len)
jumlah_barang = len(keranjang)
print(f"Total barang yang akan dibeli: {jumlah_barang}")

# 5. Mengubah isi list berdasarkan indeks (Update)
# Misal: Apel (indeks 1) diganti dengan Jeruk
# [Susu, Apel, Cokelat] -> Apel ada di indeks 1
keranjang[1] = "Jeruk"

print(f"Keranjang final: {keranjang}")