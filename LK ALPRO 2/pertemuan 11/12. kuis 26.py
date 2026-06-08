# Fungsi untuk mengecek bilangan prima
def cek_prima(nilai):

    # Bilangan prima harus lebih dari 1
    if nilai <= 1:
        return False

    # Mengecek pembagi selain 1 dan dirinya sendiri
    for i in range(2, nilai):
        if nilai % i == 0:
            return False

    return True


# Contoh penggunaan
print(cek_prima(7))
print(cek_prima(10))
print(cek_prima(13))