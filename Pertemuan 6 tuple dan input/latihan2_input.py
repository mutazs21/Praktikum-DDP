#input data siswa
nama = input("Masukkan Nama Siswa\t: ")
matpel = str(input("Masukkan Mata Pelajaran\t: "))
nilai = float(input("Masukkan Nilai\t\t: "))

#tuple & list
ket = ("Gagal","Lulus")[nilai >= 60]

#cetak dengan format print
print("------Data Nilai Siswa------"
    "\n Nama Siswa \t: %s"
    "\n Mata Pelajaran : %s"
    "\n Nilai \t\t: %.2f"
    "\n Keterangan \t: %s"
    % (nama, matpel, nilai, ket)
)
