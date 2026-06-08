angka_acak = [1, 2, 2, 3, 4, 4, 4, 5]
angka_unik = []

for angka in angka_acak:
    # Hanya masukkan ke list baru jika angka tersebut BELUM ada di sana
    if angka not in angka_unik:
        angka_unik.append(angka)

print(f"Hasil angka unik: {angka_unik}")
# Output: [1, 2, 3, 4, 5]