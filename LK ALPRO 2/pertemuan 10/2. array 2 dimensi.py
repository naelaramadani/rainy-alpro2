# Membuat array 2 dimensi
array_2d = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

# Menampilkan isi array
print("Isi Array 2 Dimensi:")
for baris in array_2d:
    for kolom in baris:
        print(kolom, end=" ")
    print()