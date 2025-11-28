print("===== Program Biodata =====")

#input data pribadi
nama = input("Masukkan Nama Lengkap\t: ")
umur = int(input("Masukkan Umur\t\t: "))
alamat = input("Masukkan Alamat\t\t: ")
tinggi = float(input("Masukkan Tinggi Badan\t: "))
nilai = float(input("Masukkan Nilai\t\t: "))

#proses
tahubLahir = 2025 - umur

#penentuan kelulusan
if nilai >= 60:
    ket = "Lulus"
else:
    ket = "Gagal"

#cetak python 2 (format %)
print("===== Biodata Anda ====="
    "\nNama \t\t: %s"
    "\nUmur \t\t: %d Tahun"
    "\nAlamat \t\t: %s"
    "\ntingi \t\t: %.2f cm"
    "\nTahun Lahir \t: %d"
    "\nKeterangan \t: %s"
    % (nama, umur, alamat, tinggi, tahubLahir, ket) 
    )

#cetak python 3.6 (f-string)
print(f"===== Biodata Anda ====="
    f"\nNama \t\t: {nama}"
    f"\nUmur \t\t: {umur} Tahun"
    f"\nAlamat \t\t: {alamat}"
    f"\ntingi \t\t: {tinggi:.2f} cm"
    f"\nTahun Lahir \t: {tahubLahir}"
    )