# Soal 1
import hashlib
import os

def hash_berkas(nama_berkas):
    with open(nama_berkas, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()
def cek_integritas_berkas(nama_berkas):
    if not os.path.exists(nama_berkas):
        print("Berkas tidak ditemukan.")
        return

    hash_sekarang = hash_berkas(nama_berkas)
    file_baseline = "baseline-" + nama_berkas
    if not os.path.exists(file_baseline):
        with open(file_baseline, "w", encoding="utf-8") as f:
            f.write(hash_sekarang)
        print("Baseline disimpan ke " + file_baseline)
    else:
        with open(file_baseline, "r", encoding="utf-8") as f:
            hash_lama = f.read().strip()

        if hash_sekarang == hash_lama:
            print("AMAN: " + nama_berkas + " tidak berubah.")
        else:
            print("PERINGATAN: " + nama_berkas + " sudah berubah!")
while True:
    print("\n1. Menu 1")
    print("2. Menu 2")
    print("3. Cek integritas berkas")
    print("0. Keluar")

    pilihan = input("Pilih [1/2/3/0]: ").strip()

    if pilihan == "1":
        print("Menjalankan pilihan 1...")
    elif pilihan == "2":
        print("Menjalankan pilihan 2...")
    elif pilihan == "3":
        nama_berkas = input("Nama berkas: ").strip()
        cek_integritas_berkas(nama_berkas)
    elif pilihan == "0":
        break
    else:
        print("Pilihan tidak valid.")# Fitur cek integritas memakai SHA-256
