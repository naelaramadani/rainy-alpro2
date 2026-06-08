baris = int(input("Masukkan jumlah baris: "))
kolom = int(input("Masukkan jumlah kolom: "))

data = []

for i in range(baris):
    isi_baris = []
    for j in range(kolom):
        nilai = int(input(f"Masukkan nilai baris {i} kolom {j}: "))
        isi_baris.append(nilai)
    data.append(isi_baris)

print("List Multidimensi:")
for baris in data:
    print(baris)
