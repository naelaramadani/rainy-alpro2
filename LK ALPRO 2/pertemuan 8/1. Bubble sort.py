def bubble_sort(arr):
    n = len(arr)
    
    # Melakukan perulangan untuk seluruh elemen dalam list
    for i in range(n):
        # Penanda (flag) untuk mengecek apakah ada pertukaran
        swapped = False
        
        # Bandingkan elemen yang berdekatan
        # (n-i-1) karena elemen di akhir sudah pasti paling besar
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                # Tukar posisi jika elemen kiri lebih besar dari kanan
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        # Jika tidak ada yang ditukar dalam satu putaran, artinya sudah urut
        if not swapped:
            break

# Contoh penggunaan:
angka = [64, 34, 25, 12, 22, 11, 90]
bubble_sort(angka)

print("Hasil urutan:", angka)