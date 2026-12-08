# Soal 3 - Rekap Nilai Praktikum (data A dan data B)

def rekap(judul, data):
    total_akhir = 0

    print(f"\n=== {judul} ===")
    print(f"{'Nama':<10}{'Tugas':>8}{'Kuis':>8}{'Nilai Akhir':>13}")
    print("-" * 39)

    # Satu loop: hitung nilai akhir dan jumlahkan totalnya
    for nama, tugas, kuis in data:
        nilai_akhir = 0.60 * tugas + 0.40 * kuis
        total_akhir += nilai_akhir
        print(f"{nama:<10}{tugas:>8.2f}{kuis:>8.2f}{nilai_akhir:>13.2f}")

    rata_rata = total_akhir / len(data)

    print("-" * 39)
    print(f"{'Rata-rata nilai akhir':<26}{rata_rata:>13.2f}")


# Masukan: list berisi tiga tuple (nama, tugas, kuis)
data_a = [("Ayu", 80, 90), ("Budi", 75, 85), ("Citra", 90, 88)]
data_b = [("Dinda", 100, 90), ("Eko", 60, 70), ("Fani", 85, 75)]

rekap("DATA A", data_a)
rekap("DATA B", data_b)