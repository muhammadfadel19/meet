# Kartu Peserta Praktikum

# Masukan
nama = input("Masukkan nama  : ")
nim = input("Masukkan NIM   : ")
kelas = input("Masukkan kelas : ")

# Proses pembersihan data
nama = nama.strip().title()
kelas = kelas.strip().upper()

# Bentuk kode peserta
kode = kelas + "-" + nim[-3:]

# Tampilkan dengan label yang sejajar
print("\n=== KARTU PESERTA PRAKTIKUM ===")
print(f"{'Nama':<8}: {nama}")
print(f"{'NIM':<8}: {nim}")
print(f"{'Kelas':<8}: {kelas}")
print(f"{'Kode':<8}: {kode}")