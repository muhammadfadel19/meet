# Soal 4 - Antrean Konsultasi Mahasiswa

# Masukan: list antrean, nama_baru, dan nama_prioritas (Uji A)
antrean = input("Masukkan antrean : ").split(",")
nama_baru = input("Masukkan nama baru: ")
nama_prioritas = input("Masukkan nama prioritas: ")

# antrean.append(nama_baru)
antrean.append(nama_baru)

# antrean.insert(0, nama_prioritas)
antrean.insert(0, nama_prioritas)

# dilayani = antrean.pop(0)
dilayani = antrean.pop(0)

# Tampilkan dilayani, antrean, len(antrean), dan antrean[:2]
print("=== ANTREAN KONSULTASI MAHASISWA ===")
print(f"{'Dilayani':<16}: {dilayani}")
print(f"{'Sisa antrean':<16}: {antrean}")
print(f"{'Jumlah tersisa':<16}: {len(antrean)}")
print(f"{'Dua terdepan':<16}: {antrean[:2]}")