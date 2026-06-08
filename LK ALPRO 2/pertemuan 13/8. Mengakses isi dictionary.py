# 1. Membuat Dictionary
mobil = {
    "merk": "Toyota",
    "model": "Corolla",
    "tahun": 2022
}

# 2. Mengakses menggunakan Kurung Siku []
print("Merk mobil:", mobil["merk"])

# 3. Mengakses menggunakan method .get() (Lebih Aman)
print("Model mobil:", mobil.get("model"))

# 4. Contoh jika kunci tidak ditemukan
print("Warna:", mobil.get("warna", "Tidak tersedia"))