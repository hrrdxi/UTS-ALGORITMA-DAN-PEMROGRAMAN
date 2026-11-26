def hitung_parkir(status, kendaraan, lama_jam):
    if kendaraan == "motor":
        biaya_awal = 2000
        tarif_tambahan = 1000
    elif kendaraan == "mobil":
        biaya_awal = 5000
        tarif_tambahan = 2000
    else:
        biaya_awal = 0
        tarif_tambahan = 0

    if lama_jam > 1:
        jam_lebih = lama_jam - 1
        biaya_tambahan = jam_lebih * tarif_tambahan
    else:
        raise ValueError("Lama parkir harus lebih dari 0 jam.")

    subtotal = biaya_awal + biaya_tambahan

    if status == "mahasiswa":
        diskon = subtotal * 0.20
    elif status == "dosen":
        diskon = subtotal * 0.30
    else:
        raise ValueError("Status pengguna tidak valid. Harus 'mahasiswa', 'dosen', atau 'pengunjung'.")

    total = subtotal - diskon
    return biaya_awal, biaya_tambahan, diskon, total

def tampilkan_hasil(nama, status, kendaraan, lama_jam, awal, tambahan, diskon, total):
    print("\n--- Rincian Pembayaran Parkir ---")
    print("Nama Pemilik     :", nama)
    print("Status Pengguna  :", status)
    print("Jenis Kendaraan  :", kendaraan)
    print("Lama Parkir      :", lama_jam, "jam")
    print("Biaya Awal       : Rp", int(awal))
    print("Biaya Tambahan   : Rp", int(tambahan))
    print("Diskon           : Rp", int(diskon))
    print("Total Pembayaran : Rp", int(total))

def main():
    while True:
        nama = input("Nama pemilik: ").strip()
        if nama != "":
            break
        print("Error: Nama pemilik tidak boleh kosong. Silakan input lagi.")

    while True:
        status = input("Status (mahasiswa/dosen/pengunjung): ").strip().lower()
        if status in ["mahasiswa", "dosen", "pengunjung"]:
            break
        print("Error: Status tidak valid! Masukkan mahasiswa, dosen, atau pengunjung.")

    while True:
        kendaraan = input("Jenis kendaraan (motor/mobil): ").strip().lower()
        if kendaraan in ["motor", "mobil"]:
            break
        print("Error: Jenis kendaraan tidak valid! Masukkan motor atau mobil.")

    while True:
        try:
            lama_jam = int(input("Lama parkir (jam): ").strip())
            if lama_jam > 0:
                break
            print("Error: Lama parkir harus lebih dari 0 jam.")
        except ValueError:
            print("Error: Masukkan angka bulat yang valid untuk lama parkir.")

    awal, tambahan, diskon, total = hitung_parkir(status, kendaraan, lama_jam)
    tampilkan_hasil(nama, status, kendaraan, lama_jam, awal, tambahan, diskon, total)

main()