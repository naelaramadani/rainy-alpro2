# Fungsi menghitung diskon belanja
def hitung_diskon(total_belanja, member=False, kupon=None):
    diskon = 0
    
    # Diskon member 10%
    if member:
        diskon += 10
        print("✅ Diskon Member 10% diterapkan")
    
    # Diskon kupon
    if kupon == "HEMAT20":
        diskon += 20
        print("✅ Kupon HEMAT20: diskon 20% diterapkan")
    elif kupon == "HEMAT10":
        diskon += 10
        print("✅ Kupon HEMAT10: diskon 10% diterapkan")
    
    # Diskon tambahan untuk belanja > 500000
    if total_belanja > 500000:
        diskon += 5
        print("✅ Bonus belanja > Rp500.000: diskon 5% diterapkan")
    
    total_diskon = total_belanja * diskon / 100
    total_bayar = total_belanja - total_diskon
    
    return total_bayar, diskon

# Demo pemanggilan fungsi
print("=== TRANSAKSI 1 ===")
bayar1, diskon1 = hitung_diskon(350000, member=True)
print(f"Total belanja: Rp350.000")
print(f"Total diskon: {diskon1}%")
print(f"Total bayar: Rp{bayar1:,.0f}")

print("\n=== TRANSAKSI 2 ===")
bayar2, diskon2 = hitung_diskon(750000, kupon="HEMAT20", member=False)
print(f"Total belanja: Rp750.000")
print(f"Total diskon: {diskon2}%")
print(f"Total bayar: Rp{bayar2:,.0f}")

print("\n=== TRANSAKSI 3 ===")
bayar3, diskon3 = hitung_diskon(600000, member=True, kupon="HEMAT10")
print(f"Total belanja: Rp600.000")
print(f"Total diskon: {diskon3}%")
print(f"Total bayar: Rp{bayar3:,.0f}")