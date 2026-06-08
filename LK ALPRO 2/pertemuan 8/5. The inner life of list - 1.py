import sys

my_list = []

for i in range(10):
    panjang = len(my_list)
    ukuran_byte = sys.getsizeof(my_list)
    print(f"Jumlah elemen: {panjang} | Ukuran di memori: {ukuran_byte} bytes")
    my_list.append(i)