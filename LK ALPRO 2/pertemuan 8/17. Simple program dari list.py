# 1. Membuat List (Inisialisasi)
kontak = ["Andi", "Budi", "Cici", "Dedi"]

# 2. Mengakses Elemen Berdasarkan Indeks
# Ingat: Komputer mulai menghitung dari 0!
print(f"Kontak pertama: {kontak[0]}")
print(f"Kontak ketiga: {kontak[2]}")

# 3. Mengakses dari Belakang (Negative Indexing)
# -1 adalah elemen paling terakhir
print(f"Kontak paling terakhir: {kontak[-1]}")

# 4. Mengetahui Jumlah Isi List
total_kontak = len(kontak)
print(f"Saat ini ada {total_kontak} orang dalam daftar.")

# 5. Menggabungkan List (Concatenation)
kontak_baru = ["Eka", "Fani"]
daftar_lengkap = kontak + kontak_baru
print(f"Daftar setelah digabung: {daftar_lengkap}")