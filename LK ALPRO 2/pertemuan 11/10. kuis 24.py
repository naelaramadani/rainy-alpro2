# Fungsi untuk mengecek tahun kabisat
def tahun_kabisat(tahun):
    if (tahun % 400 == 0) or (tahun % 4 == 0 and tahun % 100 != 0):
        return True
    else:
        return False


# Fungsi untuk menentukan jumlah hari
def jumlah_hari(tahun, bulan):

    # Bulan dengan 31 hari
    if bulan in [1, 3, 5, 7, 8, 10, 12]:
        return 31

    # Bulan dengan 30 hari
    elif bulan in [4, 6, 9, 11]:
        return 30

    # Bulan Februari
    elif bulan == 2:
        if tahun_kabisat(tahun):
            return 29
        else:
            return 28

    # Jika bulan tidak valid
    else:
        return "Bulan tidak valid"


# Contoh pemanggilan fungsi
print("Jumlah hari:", jumlah_hari(2024, 2))