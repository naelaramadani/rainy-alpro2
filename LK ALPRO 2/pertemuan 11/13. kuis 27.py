# Fungsi untuk mengecek bilangan prima
def cek_prima(nilai):

    # Bilangan prima harus lebih dari 1
    if nilai <= 1:
        return False

    # Mengecek apakah ada pembagi selain 1 dan dirinya sendiri
    for i in range(2, nilai):
        if nilai % i == 0:
            return False

    # Jika tidak ada pembagi lain
    return True


# Contoh penggunaan
print(cek_prima(2))
print(cek_prima(9))
print(cek_prima(17))