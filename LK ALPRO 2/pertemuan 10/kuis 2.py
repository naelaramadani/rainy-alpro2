# Membuat array 2 dimensi 3x3
array_2d = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Menampilkan seluruh isi array
for baris in array_2d:
    for elemen in baris:
        print(elemen, end=" ")
    print()  # pindah ke baris baru        