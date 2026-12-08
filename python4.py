# Soal 5 - Arsip Peserta Praktikum

nama_file = "peserta_praktikum.txt"

# Masukan: tiga nama awal dan satu nama tambahan
nama_awal = input("Peserta Awal : ").split(",")
nama_tambahan = input("Peserta Baru : ")

# 1. Tulis tiga nama awal (mode w, menimpa isi file lama)
with open(nama_file, "w", encoding="utf-8") as f:
    f.write("\n".join(nama_awal) + "\n")

# 2. Tambahkan satu nama (mode a)
with open(nama_file, "a", encoding="utf-8") as f:
    f.write(nama_tambahan + "\n")

# 3. Baca hasilnya (mode r)
with open(nama_file, "r", encoding="utf-8") as f:
    isi = f.read()

# Tampilkan isi file
print("=== ISI peserta_praktikum.txt ===")
print(isi, end="")