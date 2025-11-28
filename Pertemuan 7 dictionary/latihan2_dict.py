# Nested dictionary data nilai siswa
siswa = {
"S1": {"nama": "Rina",
"nilai": 85},
"S2": {"nama": "Andi",
"nilai": 90},
"S3": {"nama": "Bedu",
"nilai": 59},
"S4": {"nama": "Budi",
"nilai": 78},
"S5": {"nama": "Siti",
"nilai": 98}
}
# List untuk menampung hasil akhir (tiap elemen berupa tuple)
hasil = []

# Proses setiap data siswa
for id_siswa, data in siswa.items():
    nama = data["nama"]
    nilai = data["nilai"]
# Status kelulusan dgn tuple & list
status = ("Gagal"
,"Lulus")[nilai >= 60]
# Grade dengan if multilevel
if nilai >= 85 and nilai <= 100: grade = "A"
elif nilai >= 75 and nilai < 85: grade = "B"
elif nilai >= 60 and nilai < 75: grade = "C"
elif nilai >= 30 and nilai < 60: grade = "D"
elif nilai >= 0 and nilai < 30: grade = "E"
else: grade = "E"