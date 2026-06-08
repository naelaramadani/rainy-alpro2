# Contoh menangani error pembagian dengan nol
try:
    angka = int(input("Masukkan angka pembagi: "))
    hasil = 10 / angka
    print(f"Hasil: {hasil}")

except ZeroDivisionError:
    # Terjadi jika input adalah 0
    print("Error: Tidak bisa membagi dengan nol!")

except ValueError:
    # Terjadi jika input bukan angka (misal: huruf)
    print("Error: Masukkan harus berupa angka!")

except Exception as e:
    # Menangkap error lainnya secara umum
    print(f"Terjadi kesalahan: {e}")

finally:
    # Bagian ini akan selalu dijalankan apa pun yang terjadi
    print("Proses selesai.")