def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        # Anggap elemen pertama di sisa list adalah yang terkecil
        min_idx = i
        
        # Cari elemen yang lebih kecil di sisa list
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
                
        # Tukar elemen terkecil yang ditemukan dengan elemen di posisi i
        arr[i], arr[min_idx] = arr[min_idx], arr[i]

# Contoh penggunaan
data = [29, 10, 14, 37, 13]
selection_sort(data)
print("Hasil Selection Sort:", data)