# Program: Fungsi menghitung luas persegi panjang
def hitung_luas_persegi_panjang(panjang, lebar):
    luas = panjang * lebar
    return luas

# Memanggil fungsi dengan panjang=8, lebar=5
p = 8
l = 5
hasil = hitung_luas_persegi_panjang(p, l)

print(f"Panjang = {p}")
print(f"Lebar   = {l}")
print(f"Luas persegi panjang = {p} x {l} = {hasil}")

# Alternatif dengan keyword argument
print("\nPemanggilan dengan keyword argument:")
luas2 = hitung_luas_persegi_panjang(panjang=8, lebar=5)
print(f"Luas = {luas2}")