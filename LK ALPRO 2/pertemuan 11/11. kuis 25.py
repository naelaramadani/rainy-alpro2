# Fungsi mengecek tahun kabisat
def tahun_kabisat(tahun):
    return (tahun % 400 == 0) or (tahun % 4 == 0 and tahun % 100 != 0)


# Fungsi menentukan jumlah hari dalam bulan
def jumlah_hari(tahun, bulan):

    if bulan == 2:
        if tahun_kabisat(tahun):
            return 29
        else:
            return 28

    elif bulan in [4, 6, 9, 11]:
        return 30

    elif bulan in [1, 3, 5, 7, 8, 10, 12]:
        return 31

    else:
        return None


# Fungsi menentukan hari ke-n dalam tahun
def hari_ke_tahun(tahun, bulan, hari):

    # Mengecek validasi bulan
    if jumlah_hari(tahun, bulan) is None:
        return None

    # Mengecek validasi hari
    if hari < 1 or hari > jumlah_hari(tahun, bulan):
        return None

    total_hari = hari

    # Menjumlahkan hari dari bulan sebelumnya
    for b in range(1, bulan):
        total_hari += jumlah_hari(tahun, b)

    return total_hari


# Contoh penggunaan
print(hari_ke_tahun(2024, 3, 1))
print(hari_ke_tahun(2023, 12, 31))
print(hari_ke_tahun(2025, 2, 30))