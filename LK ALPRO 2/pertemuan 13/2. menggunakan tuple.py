# soal no 2 - Versi Data Nilai
# membuat tuple (Nama Siswa, Nilai, Status)
data_siswa = ("Budi", 85, "Lulus")

# menampilkan seluruh isi tuple
print("Data Lengkap:", data_siswa)

# mengakses elemen tuple secara spesifik
print("Nama Siswa   :", data_siswa[0])
print("Nilai Ujian  :", data_siswa[1])
print("Status Akhir :", data_siswa[2])

# looping tuple untuk melihat tipe data tiap elemen
print("--- Detail Tipe Data ---")
for info in data_siswa:
    print("Informasi:", info, "| Tipe:", type(info))