# 1. Inisialisasi List Nilai
nilai_siswa = [78, 92, 56, 89, 95, 67, 82]
print(f"Nilai awal: {nilai_siswa}")

# 2. Mengurutkan Nilai (Method Sort)
# Kita gunakan reverse=True agar urut dari yang terbesar (High Score)
nilai_siswa.sort(reverse=True)
print(f"Nilai setelah diurutkan (Besar ke Kecil): {nilai_siswa}")

# 3. Mengambil Top 3 Nilai (Slice - 1)
# Mengambil dari indeks 0 sampai sebelum indeks 3
top_3 = nilai_siswa[:3]
print(f"Pemenang (Top 3): {top_3}")

# 4. Mengambil Nilai Terendah (Slicing Negative/Last Element)
# Kita ambil elemen paling belakang setelah diurutkan
nilai_terendah = nilai_siswa[-1:]
print(f"Nilai yang butuh remedial: {nilai_terendah}")

# 5. Membalikkan Urutan Kembali (Method Reverse)
# Membalikkan daftar yang sudah terurut tadi
nilai_siswa.reverse()
print(f"Nilai dibalik (Kecil ke Besar): {nilai_siswa}")