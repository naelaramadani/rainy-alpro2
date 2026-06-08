import time

def interactive_bubble_sort(arr):
    n = len(arr)
    print(f"Mulai mengurutkan: {arr}\n")
    
    for i in range(n):
        swapped = False
        print(f"--- Putaran ke-{i+1} ---")
        
        for j in range(0, n - i - 1):
            # Tampilan visual sederhana
            print(f"Membandingkan {arr[j]} dan {arr[j+1]}", end=" ")
            
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
                print(f"-> TUKAR! Menjadi: {arr}")
            else:
                print(f"-> TETAP. Menjadi: {arr}")
            
            time.sleep(0.5) # Memberi jeda agar bisa dibaca
            
        if not swapped:
            print("\nSudah rapi! Tidak ada lagi yang perlu ditukar.")
            break
        print(f"Hasil putaran {i+1}: {arr}\n")

# Coba masukkan angka sendiri
user_input = input("Masukkan angka acak (pisahkan dengan spasi): ")
data = [int(x) for x in user_input.split()]

interactive_bubble_sort(data)
print("\nHasil Akhir:", data)