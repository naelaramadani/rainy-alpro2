# Contoh menangani beberapa error dalam satu blok
try:
    data = {"a": 10, "b": 2}
    kunci = input("Masukkan kunci (a/b): ")
    pembagi = int(input("Masukkan angka pembagi: "))
    
    hasil = data[kunci] / pembagi
    print(f"Hasil: {hasil}")

# 1. Menangani beberapa error secara spesifik satu per satu
except KeyError:
    print("Error: Kunci tidak ditemukan dalam dictionary!")
except ZeroDivisionError:
    print("Error: Tidak bisa membagi dengan nol!")
except ValueError:
    print("Error: Input harus berupa angka!")

# 2. Menangani beberapa error sekaligus dalam satu baris
# except (KeyError, ZeroDivisionError):
#     print("Terjadi kesalahan pada data atau pembagian.")

except Exception as e:
    print(f"Error tidak terduga: {e}")