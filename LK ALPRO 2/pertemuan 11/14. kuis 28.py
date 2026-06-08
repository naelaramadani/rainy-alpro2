# Fungsi konversi Liter/100km ke MPG
def Liter100km_ke_mpg(liter):

    # 1 mil = 1609.344 meter
    mil = 100000 / 1609.344

    # 1 galon = 3.785411784 liter
    galon = liter / 3.785411784

    return mil / galon


# Fungsi konversi MPG ke Liter/100km
def mpg_ke_Liter100km(mil):

    # Mengubah mil menjadi km
    km100 = (mil * 1609.344) / 100000

    # Mengubah galon menjadi liter
    liter = 3.785411784

    return liter / km100


# Contoh penggunaan
print(Liter100km_ke_mpg(3.9))
print(Liter100km_ke_mpg(7.5))
print(Liter100km_ke_mpg(10.0))

print(mpg_ke_Liter100km(60.3))
print(mpg_ke_Liter100km(31.4))
print(mpg_ke_Liter100km(23.5))