# 1. Meminta user memasukkan suatu kata
user_word = input("Masukkan sebuah kata: ")

# 2. Merubah kata ke huruf kapital
user_word = user_word.upper()

print("--- Hasil (Huruf Konsonan): ---")

# 3. Gunakan loop for
for letter in user_word:
    # 4. Gunakan percabangan if-elif-else dan instruksi continue
    if letter == "A":
        continue
    elif letter == "I":
        continue
    elif letter == "U":
        continue
    elif letter == "E":
        continue
    elif letter == "O":
        continue
    else:
        # 5. Print huruf konsonan, setiap huruf satu baris
        print(letter)