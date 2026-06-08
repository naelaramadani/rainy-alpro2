a = 1   # Start
b = 5   # Stop
c = 10  # Stop yang lebih besar
d = 0   # Start yang lebih kecil
e = -5  # Start negatif

# Contoh A: Normal Ascending (a < b)
print("--- Contoh A ---")
for i in range(a, b):
    print(i)  # Hasil: 1, 2, 3, 4

# Contoh B: Rentang lebih jauh (d < c)
print("\n--- Contoh B ---")
for j in range(d, c, 2): # Melompat 2 angka
    print(j)  # Hasil: 0, 2, 4, 6, 8

# Contoh C: Start negatif ke positif (e < a)
print("\n--- Contoh C ---")
for k in range(e, a):
    print(k)  # Hasil: -5, -4, -3, -2, -1, 0