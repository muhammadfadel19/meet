# Nota Pembelian Paket Praktikum 

# Identitas
nama_mhs = input("Nama : ").strip().title()
nim = input("NIM  : ").strip()

# Masukan 3 produk: setiap produk disimpan dalam tuple (nama, harga)
daftar = []          # menyimpan (produk, jumlah, subtotal)
total_subtotal = 0

for i in range(1, 4):
    print(f"\n--- Barang {i} ---")
    nama = input("Nama paket : ").strip()

    harga = float(input("Harga      : "))
    while harga < 0:                      # harga tidak boleh negatif
        print("Harga tidak boleh negatif.")
        harga = float(input("Harga      : "))

    jumlah = int(input("Jumlah     : "))
    while jumlah <= 0:                    # jumlah harus positif
        print("Jumlah harus lebih dari 0.")
        jumlah = int(input("Jumlah     : "))

    produk = (nama, harga)
    subtotal = produk[1] * jumlah
    total_subtotal += subtotal
    daftar.append((produk, jumlah, subtotal))

# Satu if-else: diskon 10% jika total subtotal >= 200.000
if total_subtotal >= 200000:
    diskon = 0.10 * total_subtotal
else:
    diskon = 0

bayar = total_subtotal - diskon

# Tampilkan nota: teks rata kiri, angka rata kanan, nominal 2 desimal
print("\n=== NOTA PEMBELIAN PAKET PRAKTIKUM ===")
print(f"{'Nama':<6}: {nama_mhs}")
print(f"{'NIM':<6}: {nim}")
print("-" * 55)
print(f"{'No':<4}{'Paket':<16}{'Jml':>5}{'Harga':>14}{'Subtotal':>16}")
print("-" * 55)
for no, (produk, jumlah, subtotal) in enumerate(daftar, start=1):
    print(f"{no:<4}{produk[0]:<16}{jumlah:>5d}{produk[1]:>14,.2f}{subtotal:>16,.2f}")
print("-" * 55)
print(f"{'Total subtotal':<39}{total_subtotal:>16,.2f}")
print(f"{'Diskon':<39}{diskon:>16,.2f}")
print(f"{'Bayar':<39}{bayar:>16,.2f}")