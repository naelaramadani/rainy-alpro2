# Fungsi untuk mengecek tahun kabisat
def tahun_kabisat(tahun):
    if (tahun % 400 == 0) or (tahun % 4 == 0 and tahun % 100 != 0):
        return True
    else:
        return False


# List data uji
data_uji = [2000, 2004, 1900, 2023, 2024, 2100]

# List hasil yang diharapkan
data_hasil = [True, True, False, False, True, False]


# Proses pengujian
for i in range(len(data_uji)):
    hasil_program = tahun_kabisat(data_uji[i])

    if hasil_program == data_hasil[i]:
        print(f"Tahun {data_uji[i]} : Benar")
    else:
        print(f"Tahun {data_uji[i]} : Salah")